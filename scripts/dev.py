"""Development server for PyScript template.

Reads configuration from `.env`, syncs `src/**/*.py` into `pyscript.toml`,
exports public env vars to `public/env.json`, builds Tailwind CSS if missing,
and serves the app with COOP/COEP headers for PyWorker support.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
PUBLIC_DIR = ROOT_DIR / "public"
PYSCRIPT_TOML = ROOT_DIR / "pyscript.toml"
TAILWIND_CSS = PUBLIC_DIR / "assets" / "tailwind.css"
GLOBAL_CSS = SRC_DIR / "styles" / "global.css"
ENV_JSON = PUBLIC_DIR / "env.json"


def sync_pyscript_toml() -> None:
    """Scan all Python files in src/ and sync them into pyscript.toml [files]."""
    py_files = sorted(
        p.relative_to(ROOT_DIR).as_posix()
        for p in SRC_DIR.rglob("*.py")
        if "__pycache__" not in p.parts
    )
    lines = [
        'name = "pyscript_template"',
        'description = "Production-ready PyScript + Tailwind CSS v4 + Pydantic v2 template"',
        'packages = ["pydantic"]',
        "",
        "[files]",
    ]
    for rel_path in py_files:
        target_path = rel_path.removeprefix("src/")
        lines.append(f'"./{rel_path}" = "./{target_path}"')
    lines.append("")
    PYSCRIPT_TOML.write_text("\n".join(lines), encoding="utf-8")


def export_public_env(port: int) -> dict[str, str]:
    """Export public environment variables to public/env.json."""
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    public_env = {
        "APP_ENV": os.getenv("APP_ENV", "development"),
        "APP_URL": os.getenv("APP_URL", f"http://localhost:{port}"),
        "API_BASE_URL": os.getenv("API_BASE_URL", "http://localhost:8000/api"),
    }
    ENV_JSON.write_text(json.dumps(public_env, indent=2) + "\n", encoding="utf-8")
    return public_env


def ensure_tailwind_built() -> None:
    """Compile Tailwind CSS v4 if public/assets/tailwind.css does not exist."""
    if TAILWIND_CSS.exists():
        return
    TAILWIND_CSS.parent.mkdir(parents=True, exist_ok=True)
    npx_bin = shutil.which("npx.cmd") or shutil.which("npx") or "npx"
    subprocess.run(
        [
            npx_bin,
            "@tailwindcss/cli",
            "-i",
            str(GLOBAL_CSS),
            "-o",
            str(TAILWIND_CSS),
        ],
        cwd=ROOT_DIR,
        check=True,
    )


class PyScriptDevHandler(SimpleHTTPRequestHandler):
    """HTTP handler with COOP/COEP headers and /env.json routing."""

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".py": "text/plain; charset=utf-8",
        ".toml": "application/toml; charset=utf-8",
        ".wasm": "application/wasm",
        ".json": "application/json; charset=utf-8",
        ".svg": "image/svg+xml",
    }

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, directory=str(ROOT_DIR), **kwargs)

    def translate_path(self, path: str) -> str:
        clean_path = path.split("?", 1)[0].split("#", 1)[0]
        if clean_path == "/env.json":
            return str(ENV_JSON)
        if clean_path == "/favicon.svg":
            return str(PUBLIC_DIR / "favicon.svg")
        return super().translate_path(path)

    def end_headers(self) -> None:
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main() -> None:
    """Load .env, prepare assets/config, and start the dev server."""
    load_dotenv(ROOT_DIR / ".env")
    port = int(os.getenv("PORT", "5000"))

    sync_pyscript_toml()
    export_public_env(port)
    ensure_tailwind_built()

    server = ThreadingHTTPServer(("0.0.0.0", port), PyScriptDevHandler)
    print(f"PyScript dev server running at http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down dev server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
