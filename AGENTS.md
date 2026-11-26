# AGENTS.md

Quy ước kiến trúc & code cho repository `pyscript_template`:

## 1. PyScript Hiện Đại (Bắt buộc)

- Chỉ dùng `<script type="py" src="./src/main.py" config="./pyscript.toml"></script>` (hoặc `type="mpy"`).
- Thao tác DOM qua `pyscript.web` (`page`, `Element`) và `@when` decorator.
- Gọi HTTP bất đồng bộ qua `pyscript.fetch` (được bọc trong `src/lib/http_client.py`).
- Tác vụ nặng dùng `PyWorker` (server dev đã bật header `COOP`/`COEP`).
- **CẤM TUYỆT ĐỐI** cú pháp legacy: `<py-script>`, `<py-env>`, `<py-config>`, `Element("id")` global cũ, và `requests` đồng bộ.

## 2. Kiến trúc thư mục (Thin Pages + Feature-Based Hybrid)

- Giữ `index.html` và `src/pages/` thật mỏng: chỉ ánh xạ route và mount component gốc của feature.
- Toàn bộ logic nghiệp vụ, schema, API, state riêng đặt trong `src/features/<feature_name>/`.
- Global types đặt trong `src/app_types/` (tuyệt đối không đặt tên folder là `types` để tránh đè stdlib `types`).
- Validate dữ liệu & env qua **Pydantic v2** (`BaseModel`, `Field`, `ValidationError`).

## 3. Styling, Tooling & Git

- **Tailwind CSS v4**: dùng `@tailwindcss/cli` + `@import "tailwindcss";` trong `src/styles/global.css`, build ra `public/assets/tailwind.css`.
- **Typing & Lint**: `mypy` (`strict = true`), `ruff` (`E, F, I, UP, B, SIM, ASYNC`), Prettier + `prettier-plugin-tailwindcss`.
- **Git**: Tuân thủ Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`).
