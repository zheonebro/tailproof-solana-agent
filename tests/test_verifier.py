import asyncio
import base64
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.solana_verifier import SolanaVerifier


def test_impact_pct_converts_fraction_to_percent():
    # Jupiter returns a fraction: 0.00204 means 0.204%.
    assert abs(SolanaVerifier._impact_pct({"priceImpactPct": "0.00204"}) - 0.204) < 1e-9
    assert SolanaVerifier._impact_pct({"priceImpactPct": "0"}) == 0.0
    assert SolanaVerifier._impact_pct({}) is None
    assert SolanaVerifier._impact_pct({"priceImpactPct": "bad"}) is None


def _accounts(amounts):
    return [
        {"account": {"data": [base64.b64encode(a.to_bytes(8, "little")).decode(), "base64"]}}
        for a in amounts
    ]


def _verifier_with(amounts_by_program, supply_raw):
    v = SolanaVerifier(["https://example.invalid"], "https://example.invalid", "./devnet-wallet/keypair.json")

    async def fake_rpc(method, params, devnet=False):
        if method == "getTokenSupply":
            return {"value": {"amount": str(supply_raw)}}
        if method == "getProgramAccounts":
            return _accounts(amounts_by_program.get(params[0], []))
        raise AssertionError(method)

    v._rpc = fake_rpc
    return v


def test_top10_excludes_dominant_lp_vault():
    from src.solana_verifier import SPL_TOKEN_PROGRAM

    # Vault holds 600/1000 (60%); next ten sum to 250 -> 25.0%.
    amounts = [600, 100, 50, 30, 20, 15, 10, 10, 5, 5, 5, 3, 2]
    v = _verifier_with({SPL_TOKEN_PROGRAM: amounts}, 1000)
    pct = asyncio.run(v._top10_holder_pct("MintX"))
    assert abs(pct - 25.0) < 1e-9


def test_top10_direct_when_no_dominant_holder():
    from src.solana_verifier import SPL_TOKEN_PROGRAM

    amounts = [100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 5, 5]
    v = _verifier_with({SPL_TOKEN_PROGRAM: amounts}, 1000)
    pct = asyncio.run(v._top10_holder_pct("MintY"))
    assert abs(pct - 55.0) < 1e-9  # top10 sum = 550


def test_top10_none_without_accounts():
    v = _verifier_with({}, 1000)
    assert asyncio.run(v._top10_holder_pct("MintZ")) is None
