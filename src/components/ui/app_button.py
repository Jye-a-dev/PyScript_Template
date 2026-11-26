"""Reusable Tailwind-styled button component."""

from __future__ import annotations

from typing import Literal

from utils.cn import cn

ButtonVariant = Literal["primary", "secondary", "danger", "ghost"]

_VARIANT_CLASSES: dict[ButtonVariant, str] = {
    "primary": "bg-sky-500 text-slate-950 hover:bg-sky-400 focus-visible:ring-sky-400",
    "secondary": "bg-slate-800 text-slate-100 hover:bg-slate-700 focus-visible:ring-slate-500",
    "danger": "bg-rose-500/15 text-rose-300 hover:bg-rose-500/25 focus-visible:ring-rose-400",
    "ghost": "bg-transparent text-slate-300 hover:bg-slate-800/70 focus-visible:ring-slate-500",
}


def render_app_button(
    button_id: str,
    label: str,
    *,
    variant: ButtonVariant = "primary",
    button_type: Literal["button", "submit", "reset"] = "button",
    icon_svg: str = "",
    class_name: str = "",
) -> str:
    """Render an accessible Tailwind CSS button HTML string."""
    classes = cn(
        "inline-flex items-center justify-center gap-2 rounded-lg px-4 py-2 text-sm font-semibold",
        "transition-colors focus-visible:outline-none focus-visible:ring-2",
        "disabled:cursor-not-allowed disabled:opacity-50 cursor-pointer",
        _VARIANT_CLASSES[variant],
        class_name,
    )
    return (
        f'<button id="{button_id}" type="{button_type}" class="{classes}">'
        f"{icon_svg}<span>{label}</span>"
        "</button>"
    )
