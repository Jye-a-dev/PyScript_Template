## Mô tả thay đổi

<!-- Tóm tắt ngắn gọn thay đổi và vấn đề được giải quyết -->

## Loại thay đổi

- [ ] `feat`: Tính năng mới
- [ ] `fix`: Sửa lỗi
- [ ] `refactor`: Tái cấu trúc mã nguồn
- [ ] `docs`: Cập nhật tài liệu
- [ ] `chore`: Cấu hình / tooling

## Checklist kiểm tra

- [ ] `npm run type-check` (`mypy src`) pass không lỗi
- [ ] `npm run lint` (`ruff check src scripts`) pass không lỗi
- [ ] `npm run build` biên dịch Tailwind CSS v4 thành công
- [ ] Không dùng cú pháp PyScript legacy (`<py-script>`, `<py-env>`, `<py-config>`, `Element("id")`)
