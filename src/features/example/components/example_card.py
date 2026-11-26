"""Interactive DOM controller for the example feature using pyscript.web & @when."""

from __future__ import annotations

from html import escape
from typing import Any

from pydantic import ValidationError

from components.ui.app_button import render_app_button
from components.ui.app_input import render_app_input
from features.example.schemas.example_schema import ExampleItem
from features.example.services.example_service import example_service
from features.example.types.example_types import TaskPriority
from utils.cn import cn

_LUCIDE_PLUS_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round">'
    '<path d="M5 12h14"></path><path d="M12 5v14"></path>'
    "</svg>"
)

_LUCIDE_TRASH_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round">'
    '<path d="M3 6h18"></path><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"></path>'
    '<path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"></path>'
    "</svg>"
)

_PRIORITY_BADGES: dict[TaskPriority, str] = {
    TaskPriority.LOW: "border-slate-700 bg-slate-800 text-slate-300",
    TaskPriority.MEDIUM: "border-amber-500/30 bg-amber-500/10 text-amber-300",
    TaskPriority.HIGH: "border-rose-500/30 bg-rose-500/10 text-rose-300",
}


def _render_item_row(item: ExampleItem) -> str:
    badge_class = _PRIORITY_BADGES[item.priority]
    title_class = cn(
        "text-sm font-medium transition-colors",
        "line-through text-slate-500" if item.completed else "text-slate-100",
    )
    check_label = "Done" if item.completed else "Todo"
    check_class = cn(
        "rounded-md border px-2.5 py-1 text-xs font-medium cursor-pointer transition-colors",
        (
            "border-emerald-500/40 bg-emerald-500/15 text-emerald-300"
            if item.completed
            else "border-slate-700 bg-slate-800 text-slate-300 hover:border-sky-400"
        ),
    )
    safe_title = escape(item.title)
    return (
        f'<li class="flex items-center justify-between gap-3 rounded-xl border border-slate-800 '
        f'bg-slate-900/70 px-4 py-3">'
        f'<div class="flex min-w-0 items-center gap-3">'
        f'<button type="button" data-action="toggle" data-id="{item.id}" class="{check_class}">'
        f"{check_label}</button>"
        f'<span class="{title_class} truncate">{safe_title}</span>'
        f"</div>"
        f'<div class="flex shrink-0 items-center gap-2">'
        f'<span class="rounded-full border px-2.5 py-0.5 text-xs font-medium {badge_class}">'
        f"{item.priority.value}</span>"
        f'<button type="button" data-action="remove" data-id="{item.id}" '
        f'aria-label="Remove task" class="cursor-pointer rounded-lg p-1.5 text-slate-400 '
        f'transition-colors hover:bg-rose-500/15 hover:text-rose-300">'
        f"{_LUCIDE_TRASH_SVG}</button>"
        f"</div></li>"
    )


def render_example_card() -> str:
    """Render the example feature card markup."""
    input_html = render_app_input(
        "example-title-input",
        "New Task (validated by Pydantic v2)",
        placeholder="e.g. Deploy PyScript Wasm app...",
    )
    button_html = render_app_button(
        "example-add-btn",
        "Add Task",
        variant="primary",
        button_type="submit",
        icon_svg=_LUCIDE_PLUS_SVG,
        class_name="w-full sm:w-auto",
    )
    return f"""
    <section class="rounded-2xl border border-slate-800 bg-slate-900/50 p-6 shadow-xl">
      <div class="mb-5 flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 class="text-lg font-semibold text-slate-100">Reactive Task Manager</h2>
          <p class="text-xs text-slate-400">
            Powered by <code class="text-sky-400">pyscript.web</code>,
            <code class="text-sky-400">@when</code> &amp;
            <code class="text-sky-400">Pydantic v2</code> in Wasm
          </p>
        </div>
        <span id="example-count" class="rounded-full bg-slate-800 px-3 py-1 text-xs text-slate-300">
          0 items
        </span>
      </div>

      <form id="example-form" class="mb-6 flex flex-col gap-3 sm:flex-row sm:items-end">
        <div class="flex-1">{input_html}</div>
        <div class="space-y-1.5">
          <label for="example-priority-select" class="block text-xs font-medium text-slate-300">
            Priority
          </label>
          <select
            id="example-priority-select"
            class="w-full rounded-lg border border-slate-700 bg-slate-900/90 px-3 py-2 text-sm
              text-slate-100 focus:border-sky-400 focus:outline-none"
          >
            <option value="low">Low</option>
            <option value="medium" selected>Medium</option>
            <option value="high">High</option>
          </select>
        </div>
        {button_html}
      </form>

      <ul id="example-list" class="space-y-2.5"></ul>
    </section>
    """


def _sync_list_dom() -> None:
    from pyscript.web import page

    items = example_service.items
    list_el = page["#example-list"]
    count_el = page["#example-count"]
    count_el.innerHTML = f"{len(items)} item{'s' if len(items) != 1 else ''}"
    if not items:
        list_el.innerHTML = (
            '<li class="rounded-xl border border-dashed border-slate-800 py-8 text-center '
            'text-sm text-slate-500">No tasks yet. Add one above!</li>'
        )
        return
    list_el.innerHTML = "".join(_render_item_row(item) for item in items)


def mount_example_feature() -> None:
    """Bind @when event handlers and subscribe to ExampleService."""
    from pyscript import when
    from pyscript.web import page

    example_service.subscribe(_sync_list_dom)
    _sync_list_dom()

    @when("submit", "#example-form")  # type: ignore[untyped-decorator]
    def handle_submit(event: Any) -> None:
        event.preventDefault()
        title_el = page["#example-title-input"]
        priority_el = page["#example-priority-select"]
        error_el = page["#example-title-input-error"]

        raw_title = str(title_el.value or "")
        raw_priority = TaskPriority(str(priority_el.value or "medium"))

        try:
            example_service.add_item(raw_title, raw_priority)
            title_el.value = ""
            error_el.innerHTML = ""
            error_el.classes.add("hidden")
        except ValidationError as exc:
            first_error = exc.errors()[0]["msg"]
            error_el.innerHTML = escape(first_error)
            error_el.classes.remove("hidden")

    @when("click", "#example-list")  # type: ignore[untyped-decorator]
    def handle_list_click(event: Any) -> None:
        target = event.target.closest("[data-action]")
        if not target:
            return
        action = str(target.getAttribute("data-action") or "")
        item_id = str(target.getAttribute("data-id") or "")
        if action == "toggle" and item_id:
            example_service.toggle_item(item_id)
        elif action == "remove" and item_id:
            example_service.remove_item(item_id)
