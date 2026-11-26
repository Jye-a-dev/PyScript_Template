"""Client-side hash router mapping routes to thin page controllers."""

from __future__ import annotations

from collections.abc import Callable

from pages.home_page import render_home_page
from pages.not_found_page import render_not_found_page
from stores.app_store import app_store

RouteHandler = Callable[[], None]

ROUTES: dict[str, RouteHandler] = {
    "/": render_home_page,
    "": render_home_page,
}


def resolve_current_route() -> str:
    """Read current hash route from window.location.hash."""
    import js

    raw_hash = str(js.window.location.hash or "")
    if raw_hash.startswith("#"):
        return raw_hash[1:] or "/"
    return "/"


def navigate(route: str) -> None:
    """Render the matched page controller for the given route."""
    normalized = route if route.startswith("/") else f"/{route}"
    app_store.set_route(normalized)
    handler = ROUTES.get(normalized, render_not_found_page)
    handler()


def init_router() -> None:
    """Initialize hashchange listener and render the initial route."""
    import js
    from pyodide.ffi import create_proxy

    def _on_hash_change(_event: object) -> None:
        navigate(resolve_current_route())

    js.window.addEventListener("hashchange", create_proxy(_on_hash_change))
    navigate(resolve_current_route())
