# 06. Terminology

Use the terms below **consistently** in both versions. In the Vietnamese version, give the English term in parentheses at the first occurrence only, e.g. *nhà cung cấp (Supplier)*; afterwards use the Vietnamese term alone. Terms marked **(keep)** are standard names of business objects and stay in English in both versions.

Source: `farmora_docs` (`README.md`, `analysis/`, `data-specification/`).

## Actors

| Vietnamese | English | Notes |
|---|---|---|
| Nhà cung cấp | Supplier | Farm households, household businesses, cooperatives, agricultural enterprises |
| Đơn vị thu mua | Buyer | Processors, exporters, retailers, distributors |
| Điều phối viên | Coordinator | Verifies applicants, handles exceptions and disputes |
| Quản trị viên | Admin | |
| Đơn vị vận tải | Logistics partner | Has no account on the platform |
| Đơn vị kiểm định độc lập | Independent inspector | |

## Business processes (`B0 → B8`)

| Code | Vietnamese | English |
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

## Business concepts

| Vietnamese | English |
|---|---|
| Vùng sản xuất | Production area |
| Mã số vùng trồng | Production unit code (PUC) |
| Kế hoạch sản xuất | Production plan |
| Lô hàng cung ứng | Supply Lot **(keep)** |
| Nhu cầu thu mua | Demand |
| Đề xuất cung ứng | Supplier proposal |
| Giá đặt (đấu giá) | Bid |
| Lệnh mua / lệnh bán | Buy order / sell order |
| Phiên khớp lệnh | Matching session |
| Giao dịch | Transaction |
| Bảng điều khoản giao dịch | Term Sheet **(keep)** |
| Hợp đồng | Contract |
| Kế hoạch vận chuyển | Transportation plan |
| Sự cố vận chuyển | Transportation incident |
| Biên bản giao nhận | Delivery record |
| Biên bản nghiệm thu | Acceptance record |
| Sai lệch giao nhận | Delivery discrepancy |
| Đối soát | Settlement |
| Nghĩa vụ thanh toán | Payment obligation |

## Adding terms

- Add a term here **before** using it in the report, in the same pull request.
- Prefer an established Vietnamese term; keep English only when `02-writing-style.md` allows it.

> TODO: technical terms (architecture, AI, real-time data, ...) as Chapters 2, 5 and 6 are written.
