"""Reusable Tailwind-styled input component."""

from __future__ import annotations

from utils.cn import cn


def render_app_input(
    input_id: str,
    label: str,
    *,
    placeholder: str = "",
    input_type: str = "text",
    value: str = "",
    class_name: str = "",
) -> str:
    """Render a labeled Tailwind CSS input field with an error message slot."""
    classes = cn(
        "w-full rounded-lg border border-slate-700 bg-slate-900/90 px-3.5 py-2 text-sm",
        "text-slate-100 placeholder:text-slate-500",
        "focus:border-sky-400 focus:outline-none focus:ring-2 focus:ring-sky-400/30",
        class_name,
    )
    return (
        '<div class="space-y-1.5">'
        f'<label for="{input_id}" class="block text-xs font-medium tracking-wide text-slate-300">'
        f"{label}</label>"
        f'<input id="{input_id}" type="{input_type}" value="{value}" '
        f'placeholder="{placeholder}" class="{classes}" />'
        f'<p id="{input_id}-error" class="hidden text-xs text-rose-400"></p>'
        "</div>"
    )
