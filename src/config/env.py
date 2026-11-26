"""Runtime environment configuration validated with Pydantic v2."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class AppEnv(BaseModel):
    """Typed public environment configuration loaded from ./env.json."""

    app_env: Literal["development", "staging", "production"] = Field(
        default="development",
        alias="APP_ENV",
    )
    app_url: str = Field(default="http://localhost:5000", alias="APP_URL")
    api_base_url: str = Field(default="http://localhost:8000/api", alias="API_BASE_URL")

    model_config = {"populate_by_name": True}


_current_env: AppEnv = AppEnv()


async def load_env(url: str = "./env.json") -> AppEnv:
    """Fetch public environment config via pyscript.fetch with safe fallback."""
    global _current_env
    try:
        from pyscript.fetch import fetch

        response = await fetch(url)
        if response.ok:
            payload = await response.json()
            _current_env = AppEnv.model_validate(payload)
            return _current_env
    except Exception:
        pass
    _current_env = AppEnv()
    return _current_env


def get_env() -> AppEnv:
    """Return the currently loaded environment configuration."""
    return _current_env
