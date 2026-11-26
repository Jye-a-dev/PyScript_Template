"""Home page controller (thin wrapper mounting the example feature)."""

from __future__ import annotations

from config.env import get_env
from features.example.components.example_card import mount_example_feature, render_example_card


def render_home_page() -> None:
    """Mount the home page into #page-content."""
    from pyscript.web import page

    env = get_env()
    page["#page-content"].innerHTML = f"""
    <div class="space-y-8">
      <section class="space-y-3">
        <span
          class="inline-flex items-center gap-1.5 rounded-full border border-sky-500/30
            bg-sky-500/10 px-3 py-1 text-xs font-medium text-sky-300"
        >
          Python 3.12 &bull; Pyodide Wasm &bull; Tailwind CSS v4
        </span>
        <h1 class="text-3xl font-bold tracking-tight text-slate-50 sm:text-4xl">
          Production-Ready PyScript Template
        </h1>
        <p class="max-w-2xl text-sm leading-relaxed text-slate-400">
          Thin HTML shell, feature-based Python modules, strict Mypy &amp; Ruff checks,
          and Pydantic v2 validation running natively in the browser.
          API Target: <code class="text-slate-300">{env.api_base_url}</code>
        </p>
      </section>

      {render_example_card()}
    </div>
    """
    mount_example_feature()
