"""One-shot live test: Devnet memo receipt write + on-chain verification."""
import asyncio
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.solana_verifier import SolanaVerifier

DEVNET_RPC = "https://api.devnet.solana.com"
KEYPAIR_PATH = os.path.join(os.path.dirname(__file__), "..", "devnet-wallet", "keypair.json")
PUBKEY = "GmhXJRqYPiQ9mXLyrTCyjNQ5TwU4WraiKyCdbvv7Ygak"


async def main() -> None:
    verifier = SolanaVerifier(["https://api.mainnet-beta.solana.com"], DEVNET_RPC, KEYPAIR_PATH)
    try:
        bal = await verifier._rpc("getBalance", [PUBKEY], devnet=True)
        lamports = bal["value"]
        print(f"devnet balance: {lamports / 1e9:.6f} SOL ({lamports} lamports)")
        if lamports == 0:
            print("wallet still empty; skipping memo test")
            return
        sig = await verifier.write_memo_receipt(
            pool_address="TESTPOOL1111111111111111111111111111111111",
            score=88.5,
            decision="ALERT_OPPORTUNITY",
            snapshot_raw={"test": True, "note": "first live memo receipt"},
        )
        print(f"memo signature: {sig}")
        if sig:
            await asyncio.sleep(4)
            tx = await verifier._rpc(
                "getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 0}], devnet=True
            )
            print(f"on-chain meta err: {tx['meta']['err'] if tx else 'not found'}")
            print(f"fee lamports: {tx['meta']['fee'] if tx else 'n/a'}")
            print(f"solscan: https://solscan.io/tx/{sig}?cluster=devnet")
        bal2 = await verifier._rpc("getBalance", [PUBKEY], devnet=True)
        print(f"balance after: {bal2['value'] / 1e9:.6f} SOL")
    finally:
        await verifier.aclose()


if __name__ == "__main__":
    asyncio.run(main())
