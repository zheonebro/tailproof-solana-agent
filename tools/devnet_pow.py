"""Devnet proof-of-work faucet miner (Python port of devnet-pow 0.1.4).

The official devnet RPC faucet is closed (HTTP 410) and the web faucet
blocks AI agents, so TailProof funds its Devnet memo wallet through the
public proof-of-work faucet program instead: grind a keypair whose base58
public key starts with N 'A' characters, then claim the faucet reward.

The claim transaction's fee payer needs >= 5,000 lamports to start (the
reward lands before the receipt-account rent is taken, but the network
fee is charged upfront). Fund the wallet once by any means, then this
script can refill it indefinitely.

Usage:
    python tools/devnet_pow.py --keypair ./devnet-wallet/keypair.json --target-sol 1.0
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from solders.hash import Hash
from solders.instruction import AccountMeta, Instruction
from solders.keypair import Keypair
from solders.message import Message
from solders.pubkey import Pubkey
from solders.transaction import Transaction

from src.http_util import make_async_client

PROGRAM_ID = Pubkey.from_string("PoWSNH2hEZogtCg1Zgm51FnkmJperzYDgPK4fvs8taL")
SYSTEM_PROGRAM = Pubkey.from_string("11111111111111111111111111111111")
DEVNET_RPC = "https://api.devnet.solana.com"
AIRDROP_DISCRIMINATOR = hashlib.sha256(b"global:airdrop").digest()[:8]
MIN_PROFITABLE_LAMPORTS = 895_880  # matches devnet-pow's own filter


async def rpc(client, method: str, params: list):
    resp = await client.post(
        DEVNET_RPC, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    )
    body = resp.json()
    if "error" in body:
        raise RuntimeError(f"{method} failed: {body['error']}")
    return body["result"]


def spec_pda(difficulty: int, amount: int) -> Pubkey:
    return Pubkey.find_program_address(
        [b"spec", bytes([difficulty]), amount.to_bytes(8, "little")], PROGRAM_ID
    )[0]


def source_pda(spec: Pubkey) -> Pubkey:
    return Pubkey.find_program_address([b"source", bytes(spec)], PROGRAM_ID)[0]


def receipt_pda(signer: Pubkey, difficulty: int) -> Pubkey:
    return Pubkey.find_program_address(
        [b"receipt", bytes(signer), bytes([difficulty])], PROGRAM_ID
    )[0]


async def list_faucets(client) -> list[dict]:
    result = await rpc(
        client,
        "getProgramAccounts",
        [
            str(PROGRAM_ID),
            {"encoding": "base64", "filters": [{"dataSize": 17}]},
        ],
    )
    faucets = []
    for entry in result or []:
        import base64

        data = base64.b64decode(entry["account"]["data"][0])
        if len(data) != 17:
            continue
        difficulty = data[8]
        amount = int.from_bytes(data[9:17], "little")
        spec = Pubkey.from_string(entry["pubkey"])
        source = source_pda(spec)
        balance = (await rpc(client, "getBalance", [str(source)]))["value"]
        faucets.append(
            {
                "spec": spec,
                "source": source,
                "difficulty": difficulty,
                "amount": amount,
                "balance": balance,
            }
        )
    return faucets


def grind(difficulty: int) -> Keypair:
    prefix = "A" * difficulty
    attempts = 0
    started = time.monotonic()
    while True:
        kp = Keypair()
        attempts += 1
        if str(kp.pubkey()).startswith(prefix):
            print(f"ground {kp.pubkey()} after {attempts} attempts "
                  f"({time.monotonic() - started:.1f}s)")
            return kp


async def claim(client, payer: Keypair, faucet: dict) -> str:
    signer = grind(faucet["difficulty"])
    receipt = receipt_pda(signer.pubkey(), faucet["difficulty"])
    ix = Instruction(
        PROGRAM_ID,
        AIRDROP_DISCRIMINATOR,
        [
            AccountMeta(payer.pubkey(), True, True),
            AccountMeta(signer.pubkey(), True, False),
            AccountMeta(receipt, False, True),
            AccountMeta(faucet["spec"], False, False),
            AccountMeta(faucet["source"], False, True),
            AccountMeta(SYSTEM_PROGRAM, False, False),
        ],
    )
    blockhash = (await rpc(client, "getLatestBlockhash", []))["value"]["blockhash"]
    msg = Message([ix], payer.pubkey())
    tx = Transaction([payer, signer], msg, Hash.from_string(blockhash))
    return await rpc(client, "sendTransaction", [bytes(tx).hex(), {"encoding": "hex"}])


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--keypair", default="./devnet-wallet/keypair.json")
    parser.add_argument("--target-sol", type=float, default=1.0)
    parser.add_argument("--list-only", action="store_true")
    args = parser.parse_args()

    with open(args.keypair) as fh:
        payer = Keypair.from_json(fh.read())
    print(f"payer: {payer.pubkey()}")

    async with make_async_client(timeout=30.0) as client:
        balance = (await rpc(client, "getBalance", [str(payer.pubkey())]))["value"]
        print(f"balance: {balance / 1e9:.6f} SOL")
        faucets = await list_faucets(client)
        usable = [
            f for f in faucets
            if f["balance"] >= f["amount"] and f["amount"] >= MIN_PROFITABLE_LAMPORTS
        ]
        for f in sorted(faucets, key=lambda x: (x["difficulty"], x["amount"])):
            print(f"faucet difficulty={f['difficulty']} reward={f['amount'] / 1e9:.4f} SOL "
                  f"source_balance={f['balance'] / 1e9:.4f} SOL spec={f['spec']}")
        if args.list_only:
            return
        if not usable:
            print("no funded faucets available")
            return
        if balance < 5000:
            print("payer balance below the 5,000-lamport fee minimum; "
                  "fund the wallet once (any amount) and re-run")
            return
        # Cheapest work first: lowest difficulty, then highest reward.
        usable.sort(key=lambda f: (f["difficulty"], -f["amount"]))
        target = int(args.target_sol * 1e9)
        while balance < target:
            faucet = usable[0]
            sig = await claim(client, payer, faucet)
            print(f"claimed {faucet['amount'] / 1e9:.4f} SOL: {sig}")
            await asyncio.sleep(2)
            balance = (await rpc(client, "getBalance", [str(payer.pubkey())]))["value"]
            print(f"balance: {balance / 1e9:.6f} SOL")
            faucet["balance"] -= faucet["amount"]
            if faucet["balance"] < faucet["amount"]:
                usable.pop(0)
                if not usable:
                    print("faucets exhausted")
                    break


if __name__ == "__main__":
    asyncio.run(main())
