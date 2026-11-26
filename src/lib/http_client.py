"""Async HTTP client wrapper built on pyscript.fetch."""

from __future__ import annotations

import json
from typing import Any

from app_types.api import ApiResponse
from config.env import get_env


class HttpClient:
    """Lightweight async HTTP client for browser PyScript runtime."""

    def __init__(self, base_url: str | None = None) -> None:
        self._base_url = (base_url or get_env().api_base_url).rstrip("/")

    def _build_url(self, endpoint: str) -> str:
        if endpoint.startswith(("http://", "https://")):
            return endpoint
        path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
        return f"{self._base_url}{path}"

    async def get_json(self, endpoint: str) -> ApiResponse[dict[str, Any]]:
        """Perform an async GET request and wrap the JSON payload."""
        from pyscript.fetch import fetch

        url = self._build_url(endpoint)
        try:
            response = await fetch(url, method="GET")
            if not response.ok:
                return ApiResponse(
                    success=False,
                    error=f"HTTP {response.status} from {url}",
                )
            data: dict[str, Any] = await response.json()
            return ApiResponse(success=True, data=data)
        except Exception as exc:
            return ApiResponse(success=False, error=str(exc))

    async def post_json(
        self,
        endpoint: str,
        payload: dict[str, Any],
    ) -> ApiResponse[dict[str, Any]]:
        """Perform an async POST request with JSON body."""
        from pyscript.fetch import fetch

        url = self._build_url(endpoint)
        try:
            response = await fetch(
                url,
                method="POST",
                headers={"Content-Type": "application/json"},
                body=json.dumps(payload),
            )
            if not response.ok:
                return ApiResponse(
                    success=False,
                    error=f"HTTP {response.status} from {url}",
                )
            data: dict[str, Any] = await response.json()
            return ApiResponse(success=True, data=data)
        except Exception as exc:
            return ApiResponse(success=False, error=str(exc))
