"""404 Not Found page controller."""

from __future__ import annotations


def render_not_found_page() -> None:
    """Mount the 404 page into #page-content."""
    from pyscript.web import page

    page["#page-content"].innerHTML = """
    <div class="flex flex-col items-center justify-center py-20 text-center">
      <p class="text-sm font-semibold tracking-widest text-sky-400 uppercase">404</p>
      <h1 class="mt-2 text-2xl font-bold text-slate-100">Page not found</h1>
      <p class="mt-2 text-sm text-slate-400">The requested route does not exist.</p>
      <a
        href="#/"
        class="mt-6 rounded-lg bg-sky-500 px-4 py-2 text-sm font-semibold text-slate-950
          transition-colors hover:bg-sky-400"
      >
        Back to Home
      </a>
    </div>
    """
