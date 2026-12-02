"""Shared HTTP client construction.

Some environments export a NO_PROXY value with bracketed IPv6 entries
(e.g. ``[::1]``) that httpx's URLPattern parser rejects, crashing client
construction. Building clients with ``trust_env=False`` and passing the
proxy explicitly avoids that while keeping normal proxy behavior. The
system CA bundle is preferred so TLS-inspecting egress proxies whose CA is
installed system-wide keep verifying.
"""
from __future__ import annotations

import os

import httpx

_SYSTEM_CA_CANDIDATES = (
    "/etc/ssl/certs/ca-certificates.crt",
    "/etc/pki/tls/certs/ca-bundle.crt",
    "/etc/ssl/cert.pem",
)


def make_async_client(timeout: float = 20.0, **kwargs) -> httpx.AsyncClient:
    proxy = (
        os.environ.get("HTTPS_PROXY")
        or os.environ.get("https_proxy")
        or os.environ.get("HTTP_PROXY")
        or os.environ.get("http_proxy")
    )
    verify: str | bool = True
    for candidate in _SYSTEM_CA_CANDIDATES:
        if os.path.exists(candidate):
            verify = candidate
            break
    return httpx.AsyncClient(
        timeout=timeout,
        trust_env=False,
        proxy=proxy or None,
        verify=verify,
        **kwargs,
    )
