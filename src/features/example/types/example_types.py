"""Local types and enums for the example feature."""

from __future__ import annotations

from enum import StrEnum
from typing import TypedDict


class TaskPriority(StrEnum):
    """Priority levels for example tasks."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ExampleItemDict(TypedDict):
    """Serialized shape of an example item."""

    id: str
    title: str
    priority: str
    completed: bool
