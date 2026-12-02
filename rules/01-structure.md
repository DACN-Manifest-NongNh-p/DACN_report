# 01. Cấu trúc báo cáo

Báo cáo theo **template của khoa**. Không tự thêm, bớt hay đổi thứ tự chương và mục. Nếu cần thay đổi, thống nhất với nhóm (và GVHD nếu cần) rồi cập nhật file này trước.

Đường dẫn bên dưới tính từ `content/<vi|en>/`. Hai bản có cùng tên file.

## Phần mở đầu

| Phần | Bản VI | Bản EN | File |
|---|---|---|---|
| Lời cam đoan | ✔ | ✔ (*Declaration*) | `0_Front_Matter/Declaration.tex` |
| Lời cảm ơn | ✔ | ✔ (*Acknowledgements*) | `0_Front_Matter/Acknowledgement.tex` |
| Tóm tắt báo cáo | ✔ | ✘ | `0_Front_Matter/Summary.tex` (chỉ bản VI) |
| Abstract | ✘ | ✔ | `0_Front_Matter/Abstract.tex` (chỉ bản EN) |
| Mục lục, danh mục hình, danh mục bảng | tự sinh | tự sinh | `common/body.tex` |
| Danh mục từ viết tắt | ✔ | ✔ | `0_Front_Matter/Abbreviations.tex` |

## Các chương

| Chương | Mục | Cần trình bày | File |
|---|---|---|---|
| **1. Giới thiệu** | 1.1 Động cơ của đề tài | *Why*: bối cảnh, vấn đề thực tiễn | `1_Introduction/` |
| | 1.2 Mục tiêu | *What*: đề tài cần đạt được gì | |
| | 1.3 Phạm vi | | |
| | 1.4 Ý nghĩa (thực tiễn, khoa học) | | |
| | 1.5 Cấu trúc báo cáo | | |
| **2. Kiến thức và công nghệ nền tảng** | 2.1, 2.2 | Kiến thức và công nghệ nền tảng | `2_Background/` |
| | 2.3 Kết chương | Tóm tắt; khẳng định đã bao quát đủ nền tảng cần cho đề tài | |
| **3. Công trình liên quan** | 3.1 | Công trình tương tự từ bài báo, tài liệu khoa học | `3_Related_Works/` |
| | 3.2 | Công trình tương tự từ phần mềm, công cụ, hệ thống | |
| | 3.3 Kết chương | Phân tích khoảng trống (gaps) và định vị đề tài | |
| **4. Hệ thống đề xuất** | 4.1 Ngữ cảnh nghiệp vụ | Lĩnh vực, quy trình và quy tắc nghiệp vụ; chính sách, vấn đề pháp lý và đạo đức | `4_Proposed_System/` |
| | 4.2 Mô tả hệ thống | Tổng quan và nhóm người dùng; vấn đề nghiên cứu; thách thức | |
| | 4.3 Yêu cầu | Chức năng, phi chức năng, dữ liệu; phân tích theo từng nhóm người dùng | |
| | 4.4 Kết chương | | |
| **5. Phân tích và thiết kế** | 5.1 Phân tích | Mô hình hoá quy trình nghiệp vụ (activity diagram); mô hình hoá tương tác (use case + bảng đặc tả) | `5_Analysis_Design/` |
| | 5.2 Giải pháp công nghệ | Front-end, back-end, AI; mỗi công nghệ chọn theo tiêu chí, có so sánh với lựa chọn khác | |
| | 5.3 Thiết kế | 10 mục 5.3.1 → 5.3.10, mỗi mục một file trong `5_3_Design/` | |
| | 5.4 Kết chương | | |
| **6. Hiện thực và kiểm thử** | 6.1 → 6.3 | | `6_Implementation_Testing/` |
| **7. Đánh giá hệ thống** | 7.1 → 7.3 | Đánh giá front-end, back-end, AI | `7_Evaluation/` |
| | 7.4 Kết chương | | |
| **8. Tổng kết** | 8.1 Kết quả đạt được | | `8_Conclusion/` |
| | 8.2 Hướng phát triển | Mọi hạn chế hiện tại, liên kết với hướng phát triển và kế hoạch giai đoạn sau | |

## Phần cuối

| Phần | File |
|---|---|
| Kế hoạch thực hiện Đồ án tốt nghiệp (15 tuần) | `9_Capstone_Plan.tex` |
| Tài liệu tham khảo | tự sinh từ `references.bib` |
| Phụ lục 1 (Biên bản họp nhóm), Phụ lục 2 | `Appendix/Appendix_1.tex`, `Appendix/Appendix_2.tex` |

## Quy tắc chung

- Mỗi chương nên mở đầu bằng một đoạn ngắn giới thiệu nội dung chương. Các mục *Kết chương* tóm tắt và nối sang chương sau.
- Các comment hướng dẫn (`% ...`) ở đầu mỗi file lấy từ template. Giữ lại cho đến khi viết xong mục đó.

> TODO: độ dài mong muốn cho từng chương, số trang tối đa của báo cáo.
> TODO: yêu cầu cụ thể của GVHD cho từng chương (nếu có).
