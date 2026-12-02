# Farmora — Báo cáo Đồ án chuyên ngành (CO4029)

[English](README.md) | **Tiếng Việt**

Mã nguồn LaTeX của báo cáo Đồ án chuyên ngành (CO4029), Khoa Khoa học và Kỹ thuật Máy tính, Trường Đại học Bách Khoa – ĐHQG TP.HCM.

> **Đề tài:** Xây dựng nền tảng kết nối và điều phối cung – cầu nông sản dựa trên dữ liệu thời gian thực (*Farmora*)
> **GVHD:** PGS. TS. Võ Thị Ngọc Châu · **Hội đồng:** 3L · **Ngành:** Khoa học Máy tính

Báo cáo được viết bằng **hai ngôn ngữ** trên cùng một khung dùng chung:

| Bản | File gốc | Kết quả |
|---|---|---|
| Tiếng Việt | [`main_vi.tex`](main_vi.tex) | [`build/main_vi.pdf`](build/main_vi.pdf) |
| Tiếng Anh | [`main_en.tex`](main_en.tex) | [`build/main_en.pdf`](build/main_en.pdf) |

## Thành viên

| Họ và tên | MSSV |
|---|---|
| Huỳnh Minh Tiến | 2313425 |
| Trần Nguyễn Phú Nghĩa | 2312284 |
| Nguyễn Ngọc Trúc Quỳnh | 2312912 |

## Mục lục

- [Yêu cầu cài đặt](#yêu-cầu-cài-đặt)
- [Cách build](#cách-build)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Viết báo cáo](#viết-báo-cáo)
- [Quy trình làm việc](#quy-trình-làm-việc)
- [Lỗi thường gặp](#lỗi-thường-gặp)

## Yêu cầu cài đặt

| Công cụ | Dùng để | Ghi chú |
|---|---|---|
| [MiKTeX](https://miktex.org/download) hoặc [TeX Live](https://tug.org/texlive/) | `pdflatex`, `biber`, `latexmk` | Với MiKTeX, bật *Install missing packages on-the-fly* |
| [Strawberry Perl](https://strawberryperl.com/) | Chạy `latexmk` | Bắt buộc với MiKTeX trên Windows; TeX Live trên Linux/macOS đã có Perl |
| [Python 3](https://www.python.org/downloads/) + [Pygments](https://pygments.org/) | Tô màu code (`minted`), chạy `tools/check_sync.py` | `pip install Pygments` |
| [VS Code](https://code.visualstudio.com/) + [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop) | Soạn thảo và xem PDF | Không bắt buộc |

Kiểm tra cài đặt (khởi động lại terminal hoặc VS Code sau khi cài để nhận `PATH` mới):

```powershell
pdflatex --version
biber --version
latexmk --version
pygmentize -V
```

## Cách build

```powershell
latexmk                 # cả hai bản -> build/main_vi.pdf, build/main_en.pdf
latexmk main_vi.tex     # chỉ bản Tiếng Việt
latexmk main_en.tex     # chỉ bản Tiếng Anh
latexmk -c              # xoá file trung gian
```

Mọi tuỳ chọn (`-shell-escape` cho `minted`, `biber`, thư mục đầu ra `build/`) đã khai báo trong [`.latexmkrc`](.latexmkrc), không cần thêm cờ.

**Trong VS Code:** mở thư mục `DACN_report` làm workspace. Mỗi file trong `content/vi/` và `content/en/` có dòng đầu `% !TEX root = …`, nên lưu file nào thì build lại đúng bản đó. Các file trong `common/` và `lang/` dùng chung cho cả hai bản; sau khi sửa, chạy `latexmk` trong terminal để build lại cả hai.

## Cấu trúc thư mục

```
DACN_report/
├── main_vi.tex, main_en.tex   # File gốc: chọn ngôn ngữ và thư mục nội dung
├── common/                    # Khung dùng chung (không chứa chữ phụ thuộc ngôn ngữ)
│   ├── preamble.tex           #   các package
│   ├── metadata.tex           #   mã môn, hội đồng, tên và MSSV thành viên
│   ├── layout.tex             #   định dạng chương, đánh số, header/footer, tài liệu tham khảo
│   ├── titlepage.tex          #   trang bìa
│   ├── members.tex            #   bảng danh sách thành viên
│   └── body.tex               #   thứ tự các phần của báo cáo
├── lang/
│   ├── vi.tex                 # Chuỗi tiếng Việt: tên đề tài, nhãn trang bìa, tên hình/bảng, ...
│   └── en.tex                 # Chuỗi tiếng Anh
├── content/
│   ├── vi/                    # Nội dung bản Tiếng Việt
│   └── en/                    # Nội dung bản Tiếng Anh (cùng tên file, cùng \label)
│       ├── 0_Front_Matter.tex, 0_Front_Matter/   # cam đoan, cảm ơn, tóm tắt/abstract, từ viết tắt
│       ├── 1_Introduction.tex, 1_Introduction/   # mỗi chương một file + mỗi mục một file
│       ├── ...                                   # chương 2–8
│       ├── 9_Capstone_Plan.tex                   # kế hoạch Đồ án tốt nghiệp 15 tuần
│       └── Appendix/
├── image/                     # Hình dùng chung cho cả hai bản (image/chapterN/)
├── references.bib             # Tài liệu tham khảo dùng chung
├── rules/                     # Quy tắc viết báo cáo
├── tools/check_sync.py        # Kiểm tra content/vi và content/en khớp nhau
├── AGENTS.md, CLAUDE.md       # Hướng dẫn cho các AI agent
└── build/                     # Kết quả build (chỉ commit hai file PDF)
```

Báo cáo theo template của khoa:

| Phần | Tiếng Việt | Tiếng Anh |
|---|---|---|
| Mở đầu | Lời cam đoan, Lời cảm ơn, Tóm tắt báo cáo | Declaration, Acknowledgements, Abstract |
| Danh mục | Mục lục, Danh mục từ viết tắt, hình, bảng | Contents, abbreviations, figures, tables |
| Chương 1 | Giới thiệu | Introduction |
| Chương 2 | Kiến thức và công nghệ nền tảng | Background knowledge and technologies |
| Chương 3 | Công trình liên quan | Related works |
| Chương 4 | Hệ thống đề xuất | Proposed system |
| Chương 5 | Phân tích và thiết kế | Analysis and design |
| Chương 6 | Hiện thực và kiểm thử | Implementation and testing |
| Chương 7 | Đánh giá hệ thống | System evaluation |
| Chương 8 | Tổng kết | Conclusion |
| Kế hoạch | Kế hoạch thực hiện Đồ án tốt nghiệp | Capstone Project Plan |
| Cuối báo cáo | Tài liệu tham khảo, Phụ lục | References, Appendices |

## Viết báo cáo

Quy tắc viết đầy đủ nằm trong [`rules/`](rules/README.md). Những điểm chính:

- **Viết cả hai bản.** Mỗi file trong `content/vi/` có một file cùng tên trong `content/en/`, cùng tiêu đề mục và cùng `\label`.
- **Dùng `\ContentDir` trong đường dẫn:** `\input{\ContentDir/1_Introduction/1_1_Motivation}`. Hình dùng đường dẫn chung `image/chapterN/...`.
- **Chữ cố định đặt trong `lang/`**, thông tin chung trong `common/metadata.tex`. Không ghi cứng tên đề tài, GVHD hay các nhãn trong `common/` hoặc `content/`.
- **Trích dẫn mọi nguồn bên ngoài và mọi phần có AI hỗ trợ**, từ Chương 1 đến hết báo cáo.
- Chỗ chưa viết được đánh dấu `% TODO`.

Ví dụ chèn hình:

```latex
\begin{figure}[H]
    \centering
    \includegraphics[width=0.9\textwidth]{image/chapter5/erd.png}
    \caption{Sơ đồ thực thể -- liên kết}
    \label{fig:erd}
\end{figure}
```

## Quy trình làm việc

1. Viết hoặc cập nhật bản Tiếng Việt, rồi bản Tiếng Anh, trong cùng một commit.
2. Chạy `python tools/check_sync.py` để kiểm tra hai bản cùng cấu trúc.
3. Chạy `latexmk`, đảm bảo cả hai PDF build không lỗi.
4. Commit mã nguồn cùng với `build/main_vi.pdf` và `build/main_en.pdf`.

## Lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| `spawn pdflatex ENOENT` | VS Code chưa thấy MiKTeX trong `PATH`: khởi động lại VS Code |
| `MiKTeX could not find the script engine 'perl'` | Cài Strawberry Perl rồi khởi động lại VS Code |
| `You must invoke LaTeX with the -shell-escape flag` | Build bằng `latexmk` (đọc cấu hình từ `.latexmkrc`) |
| `You must have 'pygmentize' installed` | `pip install Pygments` |
| `minted v3 ... could not find output directory` | Build bằng `latexmk`, lệnh này đặt biến `TEXMF_OUTPUT_DIRECTORY` |
| `I can't write on file 'content/....aux'` | Build bằng `latexmk`, lệnh này tạo `build/content/<ngôn ngữ>/` |
| `Undefined control sequence \ContentDir` | Đang build riêng một file con: kiểm tra dòng `% !TEX root` ở đầu file |
| Trích dẫn hiện `[?]` hoặc không thấy Tài liệu tham khảo | Build lại để `biber` chạy; mục này chỉ xuất hiện khi `references.bib` đã có tài liệu |
| Mục lục hoặc tham chiếu hiện `??` | Build thêm một lần nữa |
