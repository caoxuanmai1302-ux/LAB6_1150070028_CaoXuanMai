# BÀI THỰC HÀNH LAB 06 – AN TOÀN MẠNG VÀ GIÁM SÁT HỆ THỐNG

## 1. Thông tin sinh viên

- **Họ và tên:** Cao Xuân Mai
- **Mã số sinh viên:** 1150070028
- **Lớp:** 11_ĐH_TTMT
- **Môn học:** An toàn mạng
- **Bài thực hành:** LAB 06

## 2. Giới thiệu

Bài thực hành LAB 06 giúp sinh viên làm quen với Python trong việc xây dựng máy chủ web, kiểm tra thông tin mạng, giao tiếp TCP, kiểm tra cổng, xử lý gói tin ICMP và giám sát tài nguyên hệ thống.

Các chương trình được thực hiện và kiểm tra trên môi trường Windows bằng Python 3.14.

## 3. Cấu trúc thư mục

```text
lab-06/
│
├── hello.py
├── python_co_ban.py
├── kiem_tra_moi_truong.py
├── requirements.txt
├── README.md
│
├── webserver/
├── netscanner/
├── netcapture/
├── portscanner/
├── icmp/
├── monitor/
└── mo_rong/
```

## 4. Yêu cầu môi trường

- Hệ điều hành: Windows 10/11.
- Python: 3.14.
- Trình quản lý gói: pip.
- Các thư viện được khai báo trong `requirements.txt`.

### Cài đặt thư viện

Mở PowerShell tại thư mục `lab-06` và chạy:

```powershell
python -m pip install -r requirements.txt
```

## 5. Hướng dẫn thực hiện

### Bài 01 – Xây dựng Web Server

Thư mục: `webserver`

Các chương trình xây dựng máy chủ web bằng Python và phục vụ nội dung HTML.

Chạy:

```powershell
python .\webserver\webserver_b1.py
```

Truy cập địa chỉ mặc định:

```text
http://127.0.0.1:8080/
```

### Bài 02 – Kiểm tra Gateway IP/MAC

Thư mục: `netscanner`

Chạy:

```powershell
python .\netscanner\network_scanner.py
```

Chương trình sử dụng Scapy để kiểm tra thông tin gateway trong mạng nội bộ.

### Bài 03 – Giao tiếp và bắt gói tin TCP

Thư mục: `netcapture`

Chạy chương trình theo từng thành phần server, client và capture đã xây dựng trong thư mục.

Các chương trình thực hiện giao tiếp TCP trên máy cục bộ (loopback).

### Bài 04 – Kiểm tra trạng thái cổng

Thư mục: `portscanner`

Chạy:

```powershell
python .\portscanner\port_scanner.py
```

Chương trình kiểm tra trạng thái một số cổng trên máy cục bộ và hiển thị kết quả.

### Bài 05 – Thực hành ICMP

Thư mục: `icmp`

Chạy chương trình theo thứ tự:

```powershell
python .\icmp\icmp_listen.py
```

Mở một cửa sổ PowerShell khác:

```powershell
python .\icmp\icmp_change.py
```

Chương trình thực hành quan sát và xử lý dữ liệu ICMP trong môi trường kiểm thử cục bộ.

### Bài 06 – Giám sát hệ thống

Thư mục: `monitor`

Chạy chương trình:

```powershell
python .\monitor\monitor_b1.py
```

Các chương trình mở rộng hỗ trợ giám sát CPU, RAM và Disk.

Chế độ ngoại tuyến:

```powershell
python .\monitor\monitor-bot-offline.py
```

Chế độ ngoại tuyến mở rộng:

```powershell
python .\monitor\monitor-bot-disk.py
```

Chương trình thực hiện lấy mẫu thông tin tài nguyên hệ thống và hiển thị kết quả trực tiếp trên Terminal.

## 6. Phần mở rộng

Thư mục: `mo_rong`

Bao gồm chương trình giao diện Tkinter hỗ trợ kiểm tra trạng thái cổng.

Chạy:

```powershell
python .\mo_rong\port_gui.py
```

## 7. Kết quả thực hiện

Các chương trình được xây dựng và kiểm tra theo từng nội dung của bài thực hành. Kết quả chạy chương trình và hình ảnh minh chứng được trình bày riêng trong báo cáo thực hành.

## 8. Lưu ý

- Cài đặt đầy đủ thư viện trước khi chạy chương trình.
- Một số thao tác kiểm tra gói tin có thể cần quyền quản trị viên.
- Các bài thực hành mạng được giới hạn trong môi trường máy cá nhân, loopback hoặc mạng nội bộ được phép kiểm tra.
- Không đưa Bot Token, Chat ID hoặc thông tin xác thực cá nhân lên GitHub.
- Không đưa môi trường ảo `.venv`, thư mục `.git`, file cache và dữ liệu phát sinh vào bài nộp.
