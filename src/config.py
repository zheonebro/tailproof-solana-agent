"""Configuration loading. Secrets come from environment variables only.

Nothing in this module ever prints a secret value.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field

try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass


def _require(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


@dataclass
class Config:
    # "coingecko" (Analyst key) or "geckoterminal" (free public API,
    # used when the CoinGecko monthly credit cap is exhausted).
    data_source: str = field(default="coingecko")
    coingecko_api_key: str = field(default="")
    telegram_bot_token: str = field(default="")
    telegram_chat_id: str = field(default="")
    telegram_helper_path: str = field(default="")
    solana_rpc_urls: list[str] = field(default_factory=list)
    solana_devnet_rpc_url: str = "https://api.devnet.solana.com"
    devnet_keypair_path: str = "./devnet-wallet/keypair.json"

    @classmethod
    def from_env(cls, require_coingecko: bool = True, require_telegram: bool = False) -> "Config":
        data_source = os.environ.get("DATA_SOURCE", "coingecko").strip().lower()
        if data_source not in ("coingecko", "geckoterminal"):
            raise RuntimeError(f"Unknown DATA_SOURCE: {data_source!r} (want coingecko or geckoterminal)")
        cfg = cls(
            data_source=data_source,
            coingecko_api_key=_require("COINGECKO_API_KEY") if (require_coingecko and data_source == "coingecko") else os.environ.get("COINGECKO_API_KEY", ""),
            telegram_bot_token=_require("TELEGRAM_BOT_TOKEN") if require_telegram else os.environ.get("TELEGRAM_BOT_TOKEN", ""),
            telegram_chat_id=_require("TELEGRAM_CHAT_ID") if require_telegram else os.environ.get("TELEGRAM_CHAT_ID", ""),
            telegram_helper_path=os.environ.get("TELEGRAM_HELPER_PATH", ""),
            solana_rpc_urls=[u.strip() for u in os.environ.get(
                "SOLANA_RPC_URLS", "https://api.mainnet-beta.solana.com"
            ).split(",") if u.strip()],
            solana_devnet_rpc_url=os.environ.get("SOLANA_DEVNET_RPC_URL", "https://api.devnet.solana.com"),
            devnet_keypair_path=os.environ.get("DEVNET_KEYPAIR_PATH", "./devnet-wallet/keypair.json"),
        )
        return cfg
