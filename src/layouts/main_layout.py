"""Main application layout shell."""

from __future__ import annotations

from config.env import get_env

_LUCIDE_TERMINAL_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round" class="text-sky-400">'
    '<polyline points="4 17 10 11 4 5"></polyline>'
    '<line x1="12" x2="20" y1="19" y2="19"></line>'
    "</svg>"
)


def render_main_layout() -> str:
    """Render the top-level application shell with navbar, page slot, and footer."""
    env = get_env()
    return f"""
    <div class="flex min-h-screen flex-col bg-slate-950 text-slate-100">
      <header class="sticky top-0 z-20 border-b border-slate-800/80 bg-slate-950/85 backdrop-blur">
        <div class="mx-auto flex max-w-5xl items-center justify-between px-4 py-3.5 sm:px-6">
          <a
            href="#/"
            class="flex items-center gap-2.5 font-semibold tracking-tight text-slate-100"
          >
            {_LUCIDE_TERMINAL_SVG}
            <span>PyScript Template</span>
          </a>
          <nav class="flex items-center gap-4 text-sm text-slate-400">
            <a href="#/" class="transition-colors hover:text-sky-400">Home</a>
            <span
              class="rounded-full border border-sky-500/30 bg-sky-500/10 px-2.5 py-0.5 text-xs
                font-medium text-sky-300"
            >
              {env.app_env}
            </span>
          </nav>
        </div>
      </header>

      <main id="page-content" class="mx-auto w-full max-w-5xl flex-1 px-4 py-8 sm:px-6"></main>

      <footer class="border-t border-slate-800/70 py-5 text-center text-xs text-slate-500">
        Built with PyScript Core &bull; Python 3.12 Wasm &bull; Pydantic v2 &bull; Tailwind CSS v4
      </footer>
    </div>
    """
