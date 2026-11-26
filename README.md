# PyScript Template (Production-Ready)

Template khởi tạo ứng dụng web Frontend viết bằng **Python 3.12 trên WebAssembly (PyScript Core)** kết hợp **Pydantic v2** và **Tailwind CSS v4**, tối ưu cho cả làm việc **Solo** lẫn **Team** (`git clone`, chỉnh `.env`, `uv sync` & `npm install` là code ngay).

---

## Tech Stack

| Thành phần                  | Công nghệ / Gói                             | Phiên bản                        |
| --------------------------- | ------------------------------------------- | -------------------------------- |
| PyScript Runtime            | PyScript Core (`@pyscript/core`)            | `2026.7.2` (`0.7.31` npm)        |
| Ngôn ngữ                    | Python                                      | `3.12`                           |
| Validation & Schema         | `pydantic` (chạy trên Pyodide Wasm)         | `>=2.14.4`                       |
| CSS Framework               | `tailwindcss` + `@tailwindcss/cli` (v4)     | `^4.3.5`                         |
| Linter & Formatter (Python) | `ruff`                                      | `>=0.17.6`                       |
| Type Checker (Python)       | `mypy` (`strict = true`)                    | `>=2.4.1`                        |
| Testing                     | `pytest` + `pytest-asyncio`                 | `>=9.2.0` / `>=1.5.0`            |
| Formatter (Web/Docs)        | `prettier` + `prettier-plugin-tailwindcss`  | `^3.10.1` / `^0.8.1`             |
| Git Hooks & Commit          | `husky` + `lint-staged` + `@commitlint/cli` | `^9.1.7` / `^16.4.0` / `^20.5.3` |

---

## Yêu cầu hệ thống

- **Python `3.12+`** (đã khóa tại `.python-version`) và **[uv](https://docs.astral.sh/uv/)**.
- **Node.js `22 LTS+`** (đã khóa tại `.nvmrc`) và **npm**.
- **VS Code Extensions khuyến nghị** (đã khai báo trong `.vscode/extensions.json`):
  - `charliermarsh.ruff` (Ruff)
  - `ms-python.vscode-pylance` (Pylance — strict type checking)
  - `bradlc.vscode-tailwindcss` (Tailwind CSS IntelliSense)
  - `esbenp.prettier-vscode` (Prettier)

---

## Quick Start

```bash
# 1. Clone repository
git clone <repo-url>
cd pyscript_template

# 2. Tạo file biến môi trường từ mẫu
cp .env.example .env

# 3. Cài đặt dependencies Python & Node.js
uv sync
npm install

# 4. Khởi chạy dev server (mặc định http://localhost:5000)
npm run dev
```

Mở trình duyệt tại **`http://localhost:5000`**.

---

## Biến môi trường (`.env`)

| Biến           | Mặc định                    | Mô tả                                                                                       |
| -------------- | --------------------------- | ------------------------------------------------------------------------------------------- |
| `PORT`         | `5000`                      | Cổng chạy dev server (`scripts/dev.py` đọc trực tiếp, không hardcode trong `package.json`). |
| `APP_ENV`      | `development`               | Môi trường chạy (`development`, `staging`, `production`).                                   |
| `APP_URL`      | `http://localhost:5000`     | URL gốc của ứng dụng frontend.                                                              |
| `API_BASE_URL` | `http://localhost:8000/api` | Base URL của Backend API được `HttpClient` sử dụng trên trình duyệt.                        |

> Khi chạy `npm run dev`, `scripts/dev.py` sẽ tự động đồng bộ toàn bộ `src/**/*.py` vào `[files]` trong `pyscript.toml`, xuất biến công khai ra `public/env.json`, biên dịch Tailwind CSS (nếu chưa có) và bật header `COOP`/`COEP` hỗ trợ `PyWorker`.

---

## Cấu trúc thư mục

```text
public/
├── assets/                 # Chứa tailwind.css được build ra & tài nguyên tĩnh
└── favicon.svg
scripts/
└── dev.py                  # Dev server đọc PORT từ .env, sync pyscript.toml & public/env.json
src/
├── app_types/              # Global API models (tránh đặt tên `types` gây đè stdlib `types`)
├── components/ui/          # UI components tái sử dụng toàn app (app_button.py, app_input.py)
├── config/                 # Validate & export env typed bằng Pydantic v2 (env.py)
├── features/               # Chia theo nghiệp vụ (api/, components/, schemas/, services/, types/)
├── layouts/                # Khung giao diện chính (main_layout.py)
├── lib/                    # Wrapper pyscript.fetch (http_client.py)
├── pages/                  # Controller trang mỏng, chỉ mount layout & feature
├── router/                 # Client-side hash router (app_router.py)
├── stores/                 # Global reactive state (app_store.py)
├── styles/                 # Tailwind CSS v4 entry (global.css)
├── utils/                  # Helpers (cn.py gộp class Tailwind)
└── main.py                 # Entry point PyScript
index.html                  # HTML shell mỏng nạp PyScript Core, pyscript.toml & tailwind.css
```

**Nguyên tắc phân chia code:**

- `src/pages/`: Chỉ làm nhiệm vụ nối route sang vùng mount DOM và gọi feature component.
- `src/features/<name>/`: Chứa toàn bộ logic nghiệp vụ, schema Pydantic v2, API async và UI của từng tính năng (mỗi thành viên team có thể phụ trách độc lập 1 folder).
- `src/components/ui/`: Chỉ chứa primitive UI tái sử dụng xuyên suốt app.
- `src/stores/`: Chỉ chứa global state chia sẻ giữa nhiều feature/page.
- `src/app_types/`: Chứa global models/types (đặt tên `app_types` thay vì `types` để không che khuất module chuẩn `types` của Python).

---

## NPM Scripts

| Lệnh                 | Công dụng                                                                  |
| -------------------- | -------------------------------------------------------------------------- |
| `npm run dev`        | Chạy `scripts/dev.py` phục vụ app tại `http://localhost:<PORT>`.           |
| `npm run build`      | Biên dịch & minify Tailwind CSS v4 ra `public/assets/tailwind.css`.        |
| `npm run preview`    | Chạy `scripts/dev.py` để preview bản build.                                |
| `npm run type-check` | Kiểm tra kiểu nghiêm ngặt toàn bộ `src/` với `mypy --strict`.              |
| `npm run lint`       | Kiểm tra lint Python (`src/` và `scripts/`) với `ruff`.                    |
| `npm run format`     | Format code Python (`ruff format`) và HTML/CSS/JSON/Markdown (`prettier`). |

---

## Quy ước Git Commit (Conventional Commits)

Mọi commit đều được kiểm tra tự động qua **Husky** (`pre-commit` chạy `lint-staged`, `commit-msg` chạy `commitlint`):

- `feat: ...` — Thêm tính năng mới
- `fix: ...` — Sửa lỗi
- `refactor: ...` — Tái cấu trúc mã nguồn
- `docs: ...` — Cập nhật tài liệu
- `chore: ...` — Cập nhật cấu hình, dependencies, tooling
