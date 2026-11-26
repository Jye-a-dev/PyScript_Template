"""Pydantic v2 validation schemas for the example feature."""

from __future__ import annotations

from pydantic import BaseModel, Field

from features.example.types.example_types import TaskPriority


class ExampleCreateSchema(BaseModel):
    """Input validation schema for creating a new task item."""

    title: str = Field(
        min_length=2,
        max_length=80,
        description="Task title between 2 and 80 characters.",
    )
    priority: TaskPriority = Field(default=TaskPriority.MEDIUM)


class ExampleItem(ExampleCreateSchema):
    """Persisted/reactive task item model."""

    id: str = Field(min_length=1)
    completed: bool = Field(default=False)
