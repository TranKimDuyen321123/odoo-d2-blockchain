# Project D2 — Odoo Blockchain Certificate Verification

Hệ thống quản lý và xác thực chứng chỉ / học liệu số trên nền tảng **Odoo 17 Community**, triển khai bằng **Docker Compose** với module tùy chỉnh `cert_blockchain_verify` (tích hợp băm SHA-256 và `tx_hash` mô phỏng).

## Cấu trúc thư mục
```text
odoo-d2-blockchain/
├── addons/
│   └── cert_blockchain_verify/
│       ├── models/
│       ├── security/
│       ├── views/
│       ├── __init__.py
│       └── __manifest__.py
└── docker-compose.yml
```

## Hướng dẫn chạy nhanh
1. Clone repository:
   ```bash
   git clone [https://github.com/TranKimDuyen321123/odoo-d2-blockchain.git](https://github.com/TranKimDuyen321123/odoo-d2-blockchain.git)
   cd odoo-d2-blockchain
   ```
2. Khởi động Odoo & PostgreSQL bằng Docker Compose:
   ```bash
   docker compose up -d
   ```
3. Mở trình duyệt tại `http://localhost:8069`, tạo/chọn database và vào **Apps** → tìm `cert_blockchain_verify` → **Install** (hoặc **Upgrade** nếu đã cài).
4. Truy cập menu **Blockchain Edu** → **Chứng chỉ & Học liệu số**.

## Luồng xử lý & trạng thái
- **Bản nháp (`draft`):** Nhập thông tin chứng chỉ/học liệu, metadata gốc và tệp đính kèm.
- **Đã ghi Blockchain:** Tính mã băm **SHA-256**, sinh `tx_hash` mô phỏng và lưu mốc thời gian ghi nhận.
- **Hợp lệ:** Đối chiếu mã băm hiện tại khớp với dữ liệu gốc.
- **Bị thay đổi:** Phát hiện sai lệch khi nội dung/metadata bị chỉnh sửa sau khi ghi nhận.
- **Đã thu hồi:** Khóa hiệu lực bản ghi nhưng vẫn giữ lịch sử mã băm để tra cứu.

## Ghi chú
- Cơ chế `tx_hash` hiện tại là mô phỏng phục vụ kiểm thử tính toàn vẹn, chưa kết nối mạng blockchain công khai.
- Phần đối chiếu với **Odoo Enterprise (`Documents`)** được thực hiện trên môi trường demo (`demo.odoo.com` / `demo2.odoo.com`) và trình bày trong báo cáo kèm theo.
