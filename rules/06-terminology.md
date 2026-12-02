# 06. Bảng thuật ngữ

Dùng **thống nhất** các thuật ngữ dưới đây trong cả hai bản. Ở bản Tiếng Việt, lần xuất hiện đầu tiên ghi kèm thuật ngữ tiếng Anh trong ngoặc, ví dụ: *nhà cung cấp (Supplier)*.

Nguồn: tài liệu nghiệp vụ của dự án (`../docs/README.md`, `../docs/analysis/`, `../docs/data-specification/`).

## Tác nhân

| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| Nhà cung cấp | Supplier | Nông hộ, hộ kinh doanh, hợp tác xã, doanh nghiệp nông nghiệp |
| Đơn vị thu mua | Buyer | Doanh nghiệp chế biến, xuất khẩu, bán lẻ, thương nhân phân phối |
| Điều phối viên | Coordinator | Thẩm định hồ sơ, xử lý ngoại lệ, hỗ trợ tranh chấp |
| Quản trị viên | Admin | |
| Đơn vị vận tải | Logistics Partner | Không có tài khoản trên hệ thống |
| Đơn vị kiểm định độc lập | Independent Inspector | |

## Quy trình nghiệp vụ (`B0 → B8`)

| Mã | Tiếng Việt | Tiếng Anh |
|---|---|---|
| B0 | Tiếp nhận và xác minh nhà cung cấp | Supplier onboarding and verification |
| B0-Buyer | Đăng ký và xác minh đơn vị thu mua | Buyer registration and verification |
| B1 | Lập kế hoạch sản xuất | Production planning |
| B2 | Khai báo lô hàng cung ứng | Supply lot creation |
| B3.1 | Thu mua do đơn vị thu mua khởi xướng | Buyer-led procurement |
| B3.2 | Đấu giá do nhà cung cấp tổ chức | Supplier-led auction |
| B3.3 | Khớp lệnh nông sản theo phiên | Agricultural order matching |
| B4 | Quản lý điều khoản giao dịch và hợp đồng | Term sheet and contract management |
| B5 | Lập kế hoạch và điều phối vận chuyển | Transportation planning and coordination |
| B6 | Theo dõi vận chuyển và xử lý sự cố | Transportation tracking and incident management |
| B7 | Giao nhận và nghiệm thu | Delivery and acceptance |
| B8 | Đối soát và theo dõi thanh toán | Settlement and payment tracking |

## Khái niệm nghiệp vụ

| Tiếng Việt | Tiếng Anh |
|---|---|
| Vùng sản xuất | Production Area |
| Mã số vùng trồng | Production Unit Code (PUC) |
| Kế hoạch sản xuất | Production Plan |
| Lô hàng cung ứng | Supply Lot |
| Nhu cầu thu mua | Demand |
| Đề xuất cung ứng | Supplier Proposal |
| Giá thầu | Bid |
| Lệnh mua / lệnh bán | Buy Order / Sell Order |
| Phiên khớp lệnh | Matching Session |
| Giao dịch | Transaction |
| Bảng điều khoản giao dịch | Term Sheet |
| Hợp đồng | Contract |
| Kế hoạch vận chuyển | Transportation Plan |
| Sự cố vận chuyển | Transportation Incident |
| Biên bản giao nhận | Delivery Record |
| Biên bản nghiệm thu | Acceptance Record |
| Sai lệch giao nhận | Delivery Discrepancy |
| Đối soát | Settlement |
| Nghĩa vụ thanh toán | Payment Obligation |

> TODO: bổ sung thuật ngữ kỹ thuật (kiến trúc, AI, dữ liệu thời gian thực, ...) khi viết các chương 2, 5, 6.
