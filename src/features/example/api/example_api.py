"""Async API calls for the example feature using HttpClient (pyscript.fetch)."""

from __future__ import annotations

from app_types.api import ApiResponse
from features.example.schemas.example_schema import ExampleItem
from lib.http_client import HttpClient


async def fetch_remote_examples(
    client: HttpClient | None = None,
) -> ApiResponse[list[ExampleItem]]:
    """Fetch example items from API_BASE_URL/examples."""
    http = client or HttpClient()
    response = await http.get_json("/examples")
    if not response.success or response.data is None:
        return ApiResponse(success=False, error=response.error or "Failed to fetch examples")

    raw_items = response.data.get("items", [])
    items = [ExampleItem.model_validate(item) for item in raw_items]
    return ApiResponse(success=True, data=items)
