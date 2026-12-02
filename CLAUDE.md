# CLAUDE.md

Hướng dẫn chung cho mọi AI agent nằm trong `AGENTS.md`, được import bên dưới. Quy tắc viết báo cáo nằm trong `rules/`.

@AGENTS.md

## Riêng cho Claude Code

- Trước khi viết hoặc sửa nội dung một chương, đọc `rules/README.md` và các file quy tắc liên quan.
- Khi người dùng yêu cầu viết nội dung, viết bản Tiếng Việt trước, sau đó viết bản Tiếng Anh tương ứng, trừ khi người dùng chỉ định khác.
- Sau khi sửa: chạy `latexmk` và `python tools/check_sync.py`, kiểm tra lỗi trong `build/*.log`, rồi mới báo hoàn thành.
- Khi thay đổi bố cục hiển thị (trang bìa, bảng, hình), render trang PDF liên quan ra ảnh để tự kiểm tra trước khi báo kết quả.
- Không commit hoặc push khi người dùng chưa yêu cầu.
