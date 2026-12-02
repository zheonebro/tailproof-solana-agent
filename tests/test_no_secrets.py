"""Pre-push secret scan. A leaked CoinGecko API key disqualifies the entry,
so this test must pass before every push."""
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..")
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", ".pytest_cache", "devnet-wallet", "data", "logs"}
SKIP_FILES = {".env", "test_no_secrets.py"}

PATTERNS = [
    ("CoinGecko demo key", re.compile(r"CG-[A-Za-z0-9]{20,}")),
    ("CoinGecko pro header value", re.compile(r"x-cg-pro-api-key[\"']?\s*[:=]\s*[\"'][A-Za-z0-9\-_]{16,}[\"']")),
    ("Telegram bot token", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b")),
    ("Solana keypair byte array", re.compile(r"\[\s*\d{1,3}(\s*,\s*\d{1,3}){60,}\s*\]")),
    ("Generic secret assignment", re.compile(
        r"(?i)(api_key|apikey|secret|private_key|bot_token)\s*=\s*[\"'][^\"']{12,}[\"']")),
]

PLACEHOLDER_HINTS = ("your-", "example", "placeholder", "xxxx", "changeme")


def _iter_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name in SKIP_FILES or name.endswith((".db", ".pyc")):
                continue
            yield os.path.join(dirpath, name)


def test_no_secrets_in_repo():
    hits = []
    for path in _iter_files():
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as fh:
                text = fh.read()
        except OSError:
            continue
        for label, pattern in PATTERNS:
            for match in pattern.finditer(text):
                snippet = match.group(0)
                if any(hint in snippet.lower() for hint in PLACEHOLDER_HINTS):
                    continue
                rel = os.path.relpath(path, ROOT)
                hits.append(f"{label} in {rel}: {snippet[:40]}...")
    assert not hits, "Possible secrets found:\n" + "\n".join(hits)
