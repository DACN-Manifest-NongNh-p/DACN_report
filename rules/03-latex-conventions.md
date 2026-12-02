# 03. Quy ước LaTeX

## Tổ chức file

- Mỗi chương có một file chính `content/<lang>/<N>_<Tên>.tex` chứa `\section{...}` và `\label{sec:...}`. File này chỉ `\input` các file mục con.
- Mỗi mục n.m là một file riêng trong thư mục cùng tên chương, bắt đầu bằng `\subsection{...}`.
- Đường dẫn luôn dùng `\ContentDir`:

  ```latex
  \input{\ContentDir/4_Proposed_System/4_1_Business_Context}
  ```

- File mới trong `content/` phải có dòng đầu `% !TEX root = ...` trỏ tới `main_vi.tex` hoặc `main_en.tex` (đường dẫn tương đối).
- Không dùng `\section`, `\subsection` có dấu `*` cho nội dung trong chương, để mục lục và đánh số luôn đúng.

## Label

Label viết thường, phân cách bằng dấu gạch ngang, có tiền tố theo loại. Hai bản dùng **cùng một label**.

| Loại | Tiền tố | Ví dụ |
|---|---|---|
| Chương, mục | `sec:` | `sec:business-context` |
| Hình | `fig:` | `fig:system-architecture` |
| Bảng | `tab:` | `tab:functional-requirements` |
| Phương trình | `eq:` | `eq:matching-score` |
| Đoạn code | `lst:` | `lst:matching-service` |
| Phụ lục | `app:` | `app:meeting-minutes` |

Tham chiếu bằng `\ref{...}` kèm chữ loại phía trước: `Hình~\ref{fig:erd}`, `Bảng~\ref{tab:...}`, `Chương~\ref{sec:...}` (bản EN: `Figure~\ref{...}`, ...). Dùng `~` để chữ và số không bị tách dòng.

## Hình

- Ảnh đặt ở `image/chapterN/`, tên file viết thường, gạch ngang: `system-architecture.png`. Ưu tiên `.png` hoặc `.pdf` (vector) cho lược đồ.
- Mọi hình có `\caption` và `\label`, và phải được nhắc tới trong đoạn văn **trước** khi hình xuất hiện.

```latex
\begin{figure}[H]
    \centering
    \includegraphics[width=0.9\textwidth]{image/chapter5/system-architecture.png}
    \caption{Kiến trúc tổng quan của hệ thống Farmora}
    \label{fig:system-architecture}
\end{figure}
```

- Hình hoặc lược đồ lấy từ nguồn khác phải ghi nguồn trong caption, ví dụ `\caption{... (nguồn: \cite{key})}`.

## Bảng

- Caption của bảng đặt **phía trên** bảng. Mọi bảng có `\label`.
- Bảng dài hơn một trang dùng `longtable`.

> TODO: quy định kiểu bảng (kẻ khung đầy đủ hay `booktabs`) dùng thống nhất trong toàn báo cáo.

## Code

- Dùng `minted`, chỉ trích đoạn ngắn, cần thiết để minh hoạ. Không dán nguyên file.

```latex
\begin{minted}[fontsize=\small, breaklines]{java}
// ...
\end{minted}
```

## Khác

- Đơn vị và số liệu: có khoảng trắng giữa số và đơn vị (`50~ms`, `2~GB`).
- Dấu gạch: `--` cho khoảng (`2--5`), `---` cho gạch dài trong câu (bản EN).
- Chuỗi cố định của khung báo cáo (nhãn, tiêu đề phần) đặt trong `lang/vi.tex` và `lang/en.tex`, không ghi cứng trong `common/`.

> TODO: các quy ước LaTeX bổ sung.
