"""Reactive state & business logic for the example feature."""

from __future__ import annotations

from collections.abc import Callable
from uuid import uuid4

from features.example.schemas.example_schema import ExampleCreateSchema, ExampleItem
from features.example.types.example_types import TaskPriority


class ExampleService:
    """Manages example task items with Pydantic v2 validation."""

    def __init__(self) -> None:
        self._items: list[ExampleItem] = [
            ExampleItem(
                id="seed-1",
                title="Configure .env with PORT=5000",
                priority=TaskPriority.HIGH,
                completed=True,
            ),
            ExampleItem(
                id="seed-2",
                title="Build UI components with PyScript & Tailwind v4",
                priority=TaskPriority.MEDIUM,
                completed=False,
            ),
        ]
        self._listeners: list[Callable[[], None]] = []

    @property
    def items(self) -> list[ExampleItem]:
        """Return a shallow copy of current items."""
        return list(self._items)

    def subscribe(self, listener: Callable[[], None]) -> None:
        """Subscribe to item list changes."""
        if listener not in self._listeners:
            self._listeners.append(listener)

    def _notify(self) -> None:
        for listener in self._listeners:
            listener()

    def add_item(
        self,
        title: str,
        priority: TaskPriority = TaskPriority.MEDIUM,
    ) -> ExampleItem:
        """Validate input with Pydantic v2 and append a new item."""
        validated = ExampleCreateSchema(title=title.strip(), priority=priority)
        item = ExampleItem(
            id=uuid4().hex[:8],
            title=validated.title,
            priority=validated.priority,
            completed=False,
        )
        self._items.insert(0, item)
        self._notify()
        return item

    def toggle_item(self, item_id: str) -> None:
        """Toggle completion state of an item by ID."""
        for index, item in enumerate(self._items):
            if item.id == item_id:
                self._items[index] = item.model_copy(update={"completed": not item.completed})
                self._notify()
                return

    def remove_item(self, item_id: str) -> None:
        """Remove an item by ID."""
        next_items = [item for item in self._items if item.id != item_id]
        if len(next_items) != len(self._items):
            self._items = next_items
            self._notify()


example_service = ExampleService()
