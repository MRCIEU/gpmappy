"""Health and version endpoints."""

from __future__ import annotations

from typing import Any

from gpmappy.transport import HttpTransport


def health_api(transport: HttpTransport) -> dict[str, object]:
    return transport.request_json("GET", "/health")


def version_api(transport: HttpTransport) -> str:
    payload = transport.request_json("GET", "/v1/info/version")
    return str(payload.get("version", ""))


def gpmap_version_api(transport: HttpTransport) -> dict[str, Any]:
    payload = transport.request_json("GET", "/v1/info/version")
    return {
        "version": payload.get("version"),
        "map_version": payload.get("map_version"),
        "git_sha": payload.get("git_sha"),
        "url": transport.base_url,
    }
