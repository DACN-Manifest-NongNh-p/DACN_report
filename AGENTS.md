# AGENTS.md

Hướng dẫn cho các AI agent (Claude Code, Codex, Cursor, Copilot, ...) khi làm việc trong repo này. Đây là file hướng dẫn **chính**; `CLAUDE.md` chỉ import file này và bổ sung vài điểm riêng cho Claude Code.

## Repo này là gì

Mã nguồn LaTeX của báo cáo **Đồ án chuyên ngành (CO4029)**, HCMUT, đề tài *Xây dựng nền tảng kết nối và điều phối cung – cầu nông sản dựa trên dữ liệu thời gian thực* (Farmora). Báo cáo có **hai bản**, Tiếng Việt (`main_vi.tex`) và Tiếng Anh (`main_en.tex`), build từ cùng một khung.

Đây là repo **báo cáo**, không phải repo code của hệ thống. Tài liệu nguồn để viết nội dung nằm ngoài repo, ở thư mục cha (chỉ có trên máy đã clone đủ workspace):

| Nguồn | Nội dung |
|---|---|
| `../README.md`, `../docs/README.md` | Tổng quan nghiệp vụ Farmora, tác nhân, quy trình `B0 → B8` |
| `../docs/analysis/` | 13 tài liệu phân tích yêu cầu nghiệp vụ (BRD) |
| `../docs/data-specification/` | Đặc tả dữ liệu, ERD (69 thực thể, 15 phân hệ `M01`–`M15`) |
| `../docs/uml/activity-diagram/` | Lược đồ hoạt động (`.drawio`, `.png`) |
| `../docs/AI Architecture/` | Kiến trúc agent và ingestion của thành phần AI |
| `../agri-supply-demand-platform/` | Mã nguồn hệ thống (React, Spring Boot, Keycloak, PostgreSQL, Elasticsearch, AI service) |

## Quy tắc viết báo cáo

**Đọc [`rules/`](rules/README.md) trước khi viết hoặc sửa nội dung báo cáo.** Các quy tắc ở đó được ưu tiên hơn mọi thói quen mặc định của agent.

## Lệnh

```powershell
latexmk                      # build cả hai bản -> build/main_vi.pdf, build/main_en.pdf
latexmk main_vi.tex          # chỉ bản Tiếng Việt
latexmk main_en.tex          # chỉ bản Tiếng Anh
latexmk -C                   # xoá toàn bộ file build (khi build bị kẹt do file .aux cũ)
python tools/check_sync.py   # kiểm tra content/vi và content/en cùng cấu trúc
```

Kiểm tra lỗi sau khi build: tìm dòng dạng `file.tex:<số dòng>:` trong `build/main_vi.log` và `build/main_en.log`. Nên kiểm tra cả cảnh báo `Overfull \hbox` (chữ tràn lề).

## Kiến trúc

```
main_vi.tex / main_en.tex  → định nghĩa \ContentDir rồi nạp:
  common/preamble.tex      → package
  lang/<vi|en>.tex         → babel + tên đề tài + MỌI chữ cố định (nhãn bìa, CHƯƠNG/CHAPTER, Hình/Figure, ...)
  common/metadata.tex      → dữ liệu không phụ thuộc ngôn ngữ (mã môn, hội đồng, tên + MSSV)
  common/layout.tex        → biblatex, định dạng chương, đánh số, header/footer
  common/body.tex          → thứ tự các phần; \include{\ContentDir/<chương>}
content/<vi|en>/           → nội dung; cùng cây thư mục, cùng tên file, cùng \label ở hai bản
image/, references.bib     → dùng chung cho cả hai bản
```

## Ràng buộc bắt buộc

1. **Hai bản luôn đồng bộ.** Thêm, xoá hay đổi tên mục, hình, bảng, `\label` ở một bản thì phải làm tương ứng ở bản kia trong cùng một thay đổi. Bản Tiếng Việt là bản gốc. Chạy `python tools/check_sync.py` sau khi sửa.
2. **Đường dẫn nội dung luôn dùng `\ContentDir`**, ví dụ `\input{\ContentDir/1_Introduction/1_1_Motivation}`. Không ghi cứng `content/vi/...`.
3. **File mới trong `content/`** phải có dòng đầu `% !TEX root = <đường dẫn tương đối tới main_vi.tex hoặc main_en.tex>` để VS Code build đúng bản.
4. **Không ghi cứng chữ phụ thuộc ngôn ngữ trong `common/`.** Thêm macro `\Lbl...` vào **cả** `lang/vi.tex` và `lang/en.tex`.
5. **Không bịa nội dung.** Số liệu, kết quả kiểm thử, đánh giá, tên công nghệ, mô tả chức năng phải lấy từ tài liệu nguồn, mã nguồn hoặc từ người dùng. Nếu thiếu thông tin thì để `% TODO: ...` và báo lại cho người dùng.
6. **Trích dẫn:** mọi nội dung lấy từ nguồn bên ngoài hoặc có AI hỗ trợ phải được trích dẫn, từ Chương 1 đến hết báo cáo. Không thêm tài liệu tham khảo mà mình chưa kiểm chứng là có thật.
7. **Giữ nguyên cấu trúc chương theo template của khoa** (xem [`rules/01-structure.md`](rules/01-structure.md)). Không tự thêm, bớt hay đổi thứ tự chương, mục khi chưa được yêu cầu.
8. **`build/`:** chỉ `build/main_vi.pdf` và `build/main_en.pdf` được commit. Build lại cả hai bản trước khi commit để PDF khớp mã nguồn.

## Lưu ý kỹ thuật

- Mỗi `\section` là một **chương**, hiển thị *CHƯƠNG n.* / *CHAPTER n.* và tự sang trang mới. Trong chương dùng `\subsection`, `\subsubsection`.
- Mục không đánh số (cam đoan, phụ lục, ...) dùng mẫu `\clearpage` → `\phantomsection` → `\section*{...}` → `\addcontentsline{toc}{section}{...}`.
- Số hình, bảng, phương trình có dạng `chương.mục.số`, reset theo `\subsection`.
- Code dùng `minted` (cần `-shell-escape`, đã có trong `.latexmkrc`).
- Font encoding là `T5` cho cả hai bản (bản EN vẫn có tên riêng tiếng Việt).
