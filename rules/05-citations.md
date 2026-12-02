# 05. Trích dẫn và tài liệu tham khảo

## Bắt buộc theo template

> *For any extracted part which is from the other sources and AI's supports, citations are required from Chapter 1 to the end of the report.*

- **Mọi nội dung lấy từ nguồn bên ngoài** (bài báo, sách, tài liệu kỹ thuật, website, hình ảnh, số liệu) phải được trích dẫn bằng `\cite{...}` tại chỗ sử dụng, từ Chương 1 đến hết báo cáo.
- **Mọi nội dung có sự hỗ trợ của AI** cũng phải được ghi nhận.

> TODO: cách ghi nhận nội dung có AI hỗ trợ (ví dụ: một entry trong `references.bib` cho mỗi công cụ AI, kèm phạm vi sử dụng; hoặc một mục riêng trong phụ lục).

## Tài liệu tham khảo

- Toàn bộ tài liệu khai báo trong `references.bib`, dùng chung cho cả hai bản. Key đặt theo mẫu `<họ tác giả đầu><năm><từ khoá>`, viết thường: `fielding2000rest`, `kleppmann2017designing`.
- Mỗi entry cần đủ các trường theo loại tài liệu (`author`, `title`, `year`, `publisher`/`journal`/`booktitle`, `url` + `urldate` cho tài liệu trực tuyến).
- **Chỉ thêm tài liệu có thật và đã kiểm chứng** (DOI, link chính thức). Không thêm tài liệu không thể tìm lại được.
- Ưu tiên nguồn chính thống: bài báo khoa học, sách, tài liệu chính thức của công nghệ. Hạn chế blog cá nhân và nguồn không rõ tác giả.

## Định dạng

Template cho phép dùng một định dạng phổ biến (IEEE, ACM, Springer, ...). Hiện báo cáo dùng `biblatex` kiểu `numeric`, sắp xếp `ynt`, khai báo trong `common/layout.tex`.

> TODO: chốt định dạng trích dẫn chính thức (ví dụ IEEE: `style=ieee`) và cập nhật `common/layout.tex`.
> TODO: có giữ `\nocite{*}` (in mọi tài liệu trong `.bib`, kể cả chưa trích dẫn) hay chỉ in tài liệu được trích dẫn.
