"""Shared generic API response models using Pydantic v2."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ApiResponse[T](BaseModel):
    """Standard API response envelope."""

    success: bool = True
    message: str = ""
    data: T | None = None
    error: str | None = None


class PaginatedResponse[T](BaseModel):
    """Standard paginated API response envelope."""

    items: list[T] = Field(default_factory=list)
    total: int = Field(default=0, ge=0)
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)
