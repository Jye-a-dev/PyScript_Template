"""Global reactive application state store."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field


@dataclass
class AppState:
    """Global reactive state shared across pages and features."""

    current_route: str = "/"
    theme: str = "dark"
    _listeners: list[Callable[[], None]] = field(default_factory=list, repr=False)

    def subscribe(self, listener: Callable[[], None]) -> None:
        """Register a callback invoked whenever state changes."""
        if listener not in self._listeners:
            self._listeners.append(listener)

    def notify(self) -> None:
        """Notify all subscribers of state updates."""
        for listener in self._listeners:
            listener()

    def set_route(self, route: str) -> None:
        """Update active route and notify subscribers."""
        if self.current_route != route:
            self.current_route = route
            self.notify()


app_store = AppState()
