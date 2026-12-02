"""Solana-side verification: mint safety, holder concentration, Jupiter
tradability (including the reversed sellability quote), and Devnet memo
receipts.

All mainnet calls are read-only. The only transaction this module ever sends
is a Memo on Solana Devnet (free, no real funds), signed by a devnet-only
keypair generated locally.
"""
from __future__ import annotations

import hashlib
import json
import os

import httpx

from .scoring import SafetyChecks, Tradability

SOL_MINT = "So11111111111111111111111111111111111111112"
JUPITER_QUOTE_URL = "https://lite-api.jup.ag/swap/v1/quote"
MEMO_PROGRAM_ID = "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr"


class SolanaVerifier:
    def __init__(self, rpc_urls: list[str], devnet_rpc_url: str, devnet_keypair_path: str):
        self._rpc_urls = rpc_urls
        self._devnet_rpc_url = devnet_rpc_url
        self._devnet_keypair_path = devnet_keypair_path
        self._client = httpx.AsyncClient(timeout=20.0)

    async def aclose(self) -> None:
        await self._client.aclose()

    async def _rpc(self, method: str, params: list, devnet: bool = False):
        urls = [self._devnet_rpc_url] if devnet else self._rpc_urls
        last_exc: Exception | None = None
        for url in urls:
            try:
                resp = await self._client.post(
                    url,
                    json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                )
                resp.raise_for_status()
                body = resp.json()
                if "error" in body:
                    raise RuntimeError(f"RPC error {method}: {body['error']}")
                return body["result"]
            except Exception as exc:  # try the next RPC endpoint
                last_exc = exc
                continue
        raise RuntimeError(f"All RPC endpoints failed for {method}") from last_exc

    async def safety(self, mint: str) -> SafetyChecks:
        """Mint/freeze authority + top-10 holder concentration. Any failed
        sub-check stays None (unknown), never silently safe."""
        checks = SafetyChecks()
        try:
            info = await self._rpc(
                "getAccountInfo", [mint, {"encoding": "jsonParsed"}]
            )
            parsed = (info.get("value") or {}).get("data", {}).get("parsed", {}).get("info", {})
            if parsed:
                checks.mint_authority_revoked = parsed.get("mintAuthority") is None
                checks.freeze_authority_revoked = parsed.get("freezeAuthority") is None
        except Exception:
            pass
        try:
            supply = await self._rpc("getTokenSupply", [mint])
            total = float((supply.get("value") or {}).get("uiAmount") or 0)
            largest = await self._rpc("getTokenLargestAccounts", [mint])
            accounts = largest.get("value") or []
            top10 = sum(float(a.get("uiAmount") or 0) for a in accounts[:10])
            if total > 0:
                checks.top10_holder_pct = 100.0 * top10 / total
        except Exception:
            pass
        return checks

    async def _jupiter_quote(self, input_mint: str, output_mint: str, amount: int) -> dict | None:
        try:
            resp = await self._client.get(
                JUPITER_QUOTE_URL,
                params={
                    "inputMint": input_mint,
                    "outputMint": output_mint,
                    "amount": amount,
                    "slippageBps": 300,
                },
            )
            if resp.status_code != 200:
                return None
            return resp.json()
        except Exception:
            return None

    @staticmethod
    def _impact_pct(quote: dict) -> float | None:
        # Jupiter returns priceImpactPct as a percentage string (e.g. "0.42"
        # means 0.42%). Verified against a live quote at build time; the raw
        # value is kept in the snapshot for audit.
        try:
            return float(quote.get("priceImpactPct"))
        except (TypeError, ValueError):
            return None

    async def tradability(self, mint: str) -> Tradability:
        """Buy probe (1 SOL -> token) and reversed sellability probe
        (token -> SOL). The reversed quote is the honeypot test: no route
        back to SOL means the token cannot be sold."""
        result = Tradability()
        buy = await self._jupiter_quote(SOL_MINT, mint, 1_000_000_000)
        if buy is None:
            result.buy_price_impact_pct = None
            result.sell_route_exists = None
            return result
        result.buy_price_impact_pct = self._impact_pct(buy)
        out_amount = int(buy.get("outAmount") or 0)
        if out_amount <= 0:
            result.sell_route_exists = False
            return result
        sell = await self._jupiter_quote(mint, SOL_MINT, out_amount)
        if sell is None:
            result.sell_route_exists = False
        else:
            result.sell_route_exists = True
            result.sell_price_impact_pct = self._impact_pct(sell)
        return result

    # --- Devnet memo receipts -------------------------------------------------

    def _load_or_create_devnet_keypair(self):
        from solders.keypair import Keypair

        if os.path.exists(self._devnet_keypair_path):
            with open(self._devnet_keypair_path, "r", encoding="utf-8") as fh:
                return Keypair.from_json(fh.read())
        kp = Keypair()
        os.makedirs(os.path.dirname(self._devnet_keypair_path) or ".", exist_ok=True)
        with open(self._devnet_keypair_path, "w", encoding="utf-8") as fh:
            fh.write(kp.to_json())
        os.chmod(self._devnet_keypair_path, 0o600)
        return kp

    async def _ensure_devnet_funds(self, pubkey: str) -> None:
        balance = await self._rpc("getBalance", [pubkey], devnet=True)
        lamports = int((balance or {}).get("value") or 0)
        if lamports < 10_000_000:  # < 0.01 devnet SOL
            await self._rpc("requestAirdrop", [pubkey, 1_000_000_000], devnet=True)

    async def write_memo_receipt(self, pool_address: str, score: float, decision: str, snapshot_raw: dict) -> str | None:
        """Write `pool | score | decision | sha256(snapshot)` to Devnet Memo.
        Returns the transaction signature, or None if anything failed (a
        failed receipt never blocks an alert)."""
        try:
            from solders.hash import Hash
            from solders.instruction import Instruction
            from solders.message import Message
            from solders.pubkey import Pubkey
            from solders.transaction import Transaction

            kp = self._load_or_create_devnet_keypair()
            await self._ensure_devnet_funds(str(kp.pubkey()))
            digest = hashlib.sha256(
                json.dumps(snapshot_raw, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            memo = f"tailproof|{pool_address}|{score:.1f}|{decision}|{digest}"
            ix = Instruction(
                program_id=Pubkey.from_string(MEMO_PROGRAM_ID),
                accounts=[],
                data=memo.encode(),
            )
            blockhash = await self._rpc("getLatestBlockhash", [], devnet=True)
            recent = Hash.from_string(blockhash["value"]["blockhash"])
            msg = Message.new_with_blockhash([ix], kp.pubkey(), recent)
            tx = Transaction([kp], msg, recent)
            import base64

            raw_b64 = base64.b64encode(bytes(tx)).decode()
            signature = await self._rpc(
                "sendTransaction", [raw_b64, {"encoding": "base64"}], devnet=True
            )
            return str(signature)
        except Exception:
            return None
