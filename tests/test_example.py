"""Unit tests for Pydantic v2 schemas and ExampleService."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from features.example.services.example_service import ExampleService
from features.example.types.example_types import TaskPriority
from utils.cn import cn


def test_cn_merges_and_deduplicates() -> None:
    assert cn("px-4 py-2", False, None, "py-2 text-sm") == "px-4 py-2 text-sm"


def test_example_service_add_toggle_remove() -> None:
    service = ExampleService()
    initial_count = len(service.items)

    created = service.add_item("Write unit tests", TaskPriority.HIGH)
    assert len(service.items) == initial_count + 1
    assert created.priority == TaskPriority.HIGH
    assert created.completed is False

    service.toggle_item(created.id)
    updated = next(item for item in service.items if item.id == created.id)
    assert updated.completed is True

    service.remove_item(created.id)
    assert len(service.items) == initial_count


def test_example_service_rejects_short_title() -> None:
    service = ExampleService()
    with pytest.raises(ValidationError):
        service.add_item("a", TaskPriority.LOW)
