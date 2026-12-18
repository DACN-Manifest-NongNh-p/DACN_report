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

## Real-world business context (Section 4.1)

Parties and concepts of agricultural trade as it operates outside the platform.

| Vietnamese | English | Notes |
|---|---|---|
| Bên trung gian | Intermediary | Traders (thương lái), collectors (vựa), cooperatives acting as aggregators |
| Cơ quan quản lý | Regulator | State agency that issues production unit codes |
| Ngân hàng | Bank | |
| Hợp tác xã (HTX) | Cooperative | |
| Sản xuất theo hợp đồng | Contract farming | |
| Tổn thất thực phẩm | Food loss | |

## System functions (Section 4.2)

| Vietnamese | English |
|---|---|
| Xác minh chủ thể | Party verification |
| Quản lý nguồn cung | Supply management |
| Kết nối giao dịch | Trade matching |
| Điều phối vận hành | Operations coordination |
| Trợ lý AI | AI assistant |
| Dữ liệu thị trường thời gian thực | Real-time market data |
| Liên lạc và thông báo | Messaging and notifications |
| Vụ việc | Case |
| Danh mục dùng chung | Shared catalog |
| Quy tắc vận hành | Operating rules |
| Thông báo chung | Announcement |
| Danh bạ đơn vị vận tải | Logistics partner directory |
| Đối tác kiểm tra thực tế | On-site inspection partner |
| Xác lập giao dịch | Transaction establishment |

## AI architecture

Source: `farmora_docs/AI Architecture/`. In the Vietnamese version the English term follows in parentheses at first use.

| Vietnamese | English |
|---|---|
| Trí tuệ nhân tạo | Artificial intelligence (AI) |
| Mô hình ngôn ngữ lớn | Large language model (LLM) |
| Tác tử | Agent |
| Bộ điều phối tác tử | Agent orchestrator |
| Bộ định tuyến ý định | Intent router |
| Quản lý hội thoại | Conversation management |
| Bộ nhớ ngắn hạn / dài hạn | Short-term / long-term memory |
| Quản lý trạng thái | State management |
| Chuỗi suy luận | Chain-of-thought (CoT) |
| Bộ chọn công cụ | Tool selector |
| Bộ lọc quyền | Permission filter |
| Đánh giá rủi ro | Risk assessment |
| Truy xuất và xếp hạng lại | Retrieval and reranking |
| Lời nhắc hệ thống | System prompt |
| Khuôn mẫu kết quả | Result template |
| Nạp tri thức | Ingestion |
| Cổng tiếp nhận | Ingestion gateway |
| Kiểm tra hợp lệ | Validation |
| Khử trùng lặp | Deduplication |
| Tiến trình xử lý | Worker |
| Làm sạch / phân đoạn | Clean / chunk |
| Bổ sung siêu dữ liệu | Metadata enrichment |
| Trích xuất tri thức | Knowledge extraction |
| Thực thể / quan hệ | Entity / relation |
| Vector nhúng / mô hình nhúng | Embedding / embedding model |
| Lập chỉ mục | Indexing |
| Đối chiếu chéo | Cross reference |
| Quản lý phiên bản | Versioning |
| Cơ sở dữ liệu vector / đồ thị | Vector / graph database |
| Sinh câu trả lời tăng cường bằng truy xuất | Retrieval-augmented generation (RAG) |
| Truy xuất lai | Hybrid retrieval |
| Gộp thứ hạng nghịch đảo | Reciprocal rank fusion (RRF) |
| Bí danh chỉ mục | Index alias |
| Gọi hàm | Function calling |
| Lượt (của trợ lý) | Turn |
| Ảnh chụp trang | Page snapshot |
| Kho tri thức | Knowledge base |

## Real-time architecture

Source: the team's real-time architecture diagram; `farmora_docs/analysis/3.3`.

| Vietnamese | English |
|---|---|
| Sổ lệnh | Order book |
| Lệnh mua / lệnh bán | Buy order / sell order |
| Kênh sự kiện | Event bus |
| Cổng thời gian thực | Real-time gateway |
| Redis Sentinel: nút chính, nút bản sao, nút giám sát | Redis Sentinel: master, replica, sentinel node |
| Bảng outbox / thành phần chuyển tiếp outbox | Outbox table / outbox relay |
| Tiến trình cập nhật trạng thái | Projection worker |
| Bộ cân bằng tải | Load balancer |
| Kênh phát--nhận | Publish--subscribe (Pub/Sub) channel |

## Analysis and design (Chapter 5)

| Vietnamese | English |
|---|---|
| Lược đồ hoạt động | Activity diagram |
| Lược đồ use case | Use case diagram |
| Đặc tả use case | Use case specification |
| Tác nhân (trong lược đồ use case) | Actor |
| Khách (người chưa đăng nhập) | Guest |
| Bên phụ trách vận chuyển | Party in charge of transport |
| Sơ đồ trang (sitemap) | Sitemap |
| Lược đồ thành phần | Component diagram |
| Thành phần con (trong lược đồ thành phần) | Nested component |
| Cổng (trong lược đồ thành phần) | Port |
| Giao diện cung cấp, giao diện yêu cầu | Provided interface, required interface |
| Đầu nối lắp ráp | Assembly connector |
| Kiến trúc nguyên khối phân lớp | Layered monolith |
| Vi dịch vụ | Microservices |
| Kiến trúc hướng sự kiện | Event-driven architecture |
| Kiến trúc phi máy chủ | Serverless architecture |
| Web Client (tên thành phần ứng dụng web) | Web Client |
| Business Service (tên thành phần xử lý nghiệp vụ) | Business Service |
| Lược đồ lớp | Class diagram |
| Lớp miền, lược đồ lớp miền | Domain class, domain class diagram |
| Gói (trong lược đồ lớp) | Package |
| Bội số | Multiplicity |
| Quan hệ hợp thành | Composition |
| Quan hệ tổng quát hóa | Generalization |
| Thiết kế luận lý | Logical design |
| Thiết kế vật lý | Physical design |
| Lược đồ thực thể – mối liên kết (ERD) | Entity-relationship diagram (ERD) |
| Thực thể, thực thể yếu | Entity, weak entity |
| Mối liên kết, mối liên kết định danh | Relationship, identifying relationship |
| Thuộc tính khóa, khóa bộ phận | Key attribute, partial key |
| Thuộc tính đa trị, dẫn xuất, phức hợp | Multivalued, derived, composite attribute |
| Tham gia toàn phần, tham gia bộ phận | Total participation, partial participation |
| Chuyên biệt hóa rời nhau | Disjoint specialization |
| Cột kiểm toán | Audit column |
| Bảng lịch sử bất biến | Immutable history table |
| Khóa chính, khóa ngoại | Primary key, foreign key |
| Ràng buộc, ràng buộc bảng | Constraint, table constraint |
| Kiểu dữ liệu | Data type |
| Khóa thay thế, mã nghiệp vụ | Surrogate key, business code |
| Khóa ngoại dẫn xuất | Derived foreign key |
| Lớp cha, lớp con | Superclass, subclass |
| Thuộc tính danh mục | Catalog attribute |
| Giá trị liệt kê | Enumerated value |
| Kho đối tượng | Object storage |
| Endpoint **(keep)** | Endpoint |
| Vùng đường dẫn, vùng vai trò | Path area, role area |
| Thao tác chuyển trạng thái | State transition action |
| Tham số truy vấn | Query parameter |
| Thân yêu cầu, thân phản hồi | Request body, response body |
| Mã trạng thái HTTP | HTTP status code |
| Chi tiết lỗi (Problem Details) | Problem Details |
| Luồng SSE | SSE stream |
| Sự kiện giữ kết nối | Keep-alive event |
| Giới hạn tần suất | Rate limit |
| Mã truy cập | Access token |
| Luồng xử lý (của API) | Flow (of an API) |
| Test case **(keep)** | Test case |
| Kiểm thử đơn vị, tích hợp, hệ thống, chấp nhận | Unit, integration, system, acceptance testing |
| Kiểm thử phi chức năng | Non-functional testing |
| Kỹ thuật hộp đen | Black-box technique |
| Phân vùng tương đương, giá trị biên | Equivalence partitioning, boundary value |
| Bảng quyết định | Decision table |
| Kiểm thử chuyển trạng thái | State transition testing |
| Điều kiện trước | Precondition |
| Kết quả mong đợi | Expected result |
| Môi trường kiểm thử | Test environment |
| Tiêu chí nghiệm thu | Acceptance criteria |
| Chính sách xử lý nghiệp vụ | Business processing policy |
| Thời hạn và ngưỡng xử lý | Processing deadlines and thresholds |
| Giờ đóng sổ (phiên khớp lệnh) | Cut-off (matching session) |
| Dung sai số lượng | Quantity tolerance |
| Gắn cờ quá hạn | Flag as overdue |
| Giá giới hạn (trong lệnh) | Limit price |
| Bên thứ ba; dịch vụ kỹ thuật của bên thứ ba | Third party; third-party technical service |
| Quyền xem dữ liệu nhạy cảm | Access to sensitive data |

## Implementation (Chapter 6)

| Vietnamese | English |
|---|---|
| Kho mã nguồn (repository) | Repository |
| Mã truy cập JWT | JWT access token |

## Adding terms

- Add a term here **before** using it in the report, in the same pull request.
- Prefer an established Vietnamese term; keep English only when `02-writing-style.md` allows it.

> TODO: technical terms (architecture, AI, real-time data, ...) as Chapters 2, 5 and 6 are written.
