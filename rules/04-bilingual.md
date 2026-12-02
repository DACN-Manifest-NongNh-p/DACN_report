# 04. Đồng bộ hai bản Việt – Anh

## Nguyên tắc

- **Bản Tiếng Việt là bản gốc.** Viết hoặc sửa bản VI trước, sau đó cập nhật bản EN tương ứng **trong cùng một commit**.
- Hai bản có **cùng nội dung**: cùng các ý, cùng hình, bảng, số liệu và trích dẫn. Bản EN là bản dịch đầy đủ, không phải bản tóm tắt.
- Dịch theo ý, viết tự nhiên theo văn phong học thuật tiếng Anh, không dịch máy từng chữ. Thuật ngữ theo `06-terminology.md`.

## Những thứ phải giống hệt nhau

- Danh sách file trong `content/vi/` và `content/en/` (trừ `Summary.tex` chỉ có ở VI và `Abstract.tex` chỉ có ở EN).
- Số lượng và thứ tự `\section`, `\subsection`, `\subsubsection` trong mỗi file.
- Toàn bộ `\label`, `\ref`, `\cite`.
- Đường dẫn ảnh (hai bản dùng chung `image/`).

## Những thứ được phép khác

- Phần mở đầu: bản VI có *Tóm tắt báo cáo*, bản EN có *Abstract*.
- Caption và chữ trong bảng (dịch theo ngôn ngữ của bản).
- Bảng *Danh mục từ viết tắt*: bản VI có thêm cột nghĩa tiếng Việt.

## Kiểm tra

```powershell
python tools/check_sync.py
```

Script báo file nào chỉ có ở một bản, hoặc file nào khác số mục và label giữa hai bản. Script **không** kiểm tra được nội dung đã dịch đủ hay chưa, nên vẫn cần người đọc lại.

> TODO: phân công ai phụ trách bản EN, quy trình review bản dịch.
