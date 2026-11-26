"""PyScript application entry point."""

from __future__ import annotations

import asyncio

from config.env import load_env
from layouts.main_layout import render_main_layout
from router.app_router import init_router


async def bootstrap() -> None:
    """Load runtime config, mount main layout, and start client-side router."""
    from pyscript.web import page

    await load_env()
    page["#app"].innerHTML = render_main_layout()
    init_router()


asyncio.ensure_future(bootstrap())
