# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Số giao dịch (int) | in k giao dịch mới nhất trước, dạng "<mã> | <nội dung> | <+/-tiền>" | k lớn hơn số giao dịch: in tất cả; lịch sử rỗng: không in gì, k không phải số nguyên hoặc <= 0 in thông báo lỗi nhập |
| 2 | nội dung (str), số tiền (int) | Tự sinh mã, thêm vào cuối ds và in Đã ghi <mã>: <+/-tiền>đ. | Số tiền sai như 0, -0, 1.5, chữ, chỉ có dấu: `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)`; nội dung trống: `Lỗi: Nội dung không được để trống` |
| 3 | n (int) | In bảng số phần tử | getsizeof (byte) và các mốc thay đổi dung lượng từ capacity_steps(n) | sys.getsizeof thực tế trên chính máy chạy, không phải con số chép từ đề, n không phải số nguyên hoặc ngoài 1–100 in thông báo lỗi nhập n không hợp lệ rồi quay lại menu chính. |
| 4 | - | In bảng n | insert(0) (ms) | đọc từ cuối (ms) cho cả 3 mốc | - |
| 5 | Lựa chọn menu (str) | thoát và in mata ou | Nhập ngoài 1–5 in thông báo lỗi |

## 2. Luồng chương trình
hiển thị menu chính (1 đến 5):
- Chọn 1: Nhập k, kiểm tra hợp lệ; nếu sai thì báo lỗi, đúng và lịch sử không rỗng, gọi latest_first đọc chỉ số từ cuối rồi append, không làm đổi lịch sử rồi in tối đa k giao dịch mới nhất
- Chọn 2: Nhập nội dung và số tiền, kiểm tra hợp lệ; nếu sai in đúng thông báo lỗi, đúng thì sinh mã mới, thêm giao dịch vào cuối lịch sử và in thông báo Đã ghi <mã>: <+/-tiền>đ..
- Chọn 3: Nhập n (1–100), kiểm tra hợp lệ; nếu sai báo lỗi, đúng thì gọi capacity_steps(n) và in bảng các mốc dung lượng.
- Chọn 4: Tạo dữ liệu bằng make_big_txs(n) với n = 20.000, 40.000, 80.000, đo thời gian statement_slow và latest_first, in bảng kết quả (ms)
- Chọn 5: Thoát vòng lặp và kết thúc
Nhập khác 1–5: In thông báo lỗi và quay lại menu chính, lặp lại chương trình cho đến khi chọn 5

## 3. insert(0) và đọc từ cuối

Phiên bản Python, máy đo: Ver Python 3.14.5
Máy đo: Host Name:                 MSI
OS Name:                   Microsoft Windows 11 Home Single Language
OS Version:                10.0.22631 N/A Build 22631
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Workstation
OS Build Type:             Multiprocessor Free
Registered Owner:          PC
Registered Organization:   
Product ID:                00356-24678-27041-AAOEM
Original Install Date:     25/07/2024, 2:51:30 CH
System Boot Time:          07/12/2026, 12:46:44 CH
System Manufacturer:       Micro-Star International Co., Ltd.
System Model:              Thin GF63 12VE
System Type:               x64-based PC
Processor(s):              1 Processor(s) Installed.
                           [01]: Intel64 Family 6 Model 154 Stepping 3 GenuineIntel ~2000 Mhz
BIOS Version:              American Megatrends International, LLC. E16R8IMS.10B, 24/05/2023
Windows Directory:         C:\Windows
System Directory:          C:\Windows\system32
Boot Device:               \Device\HarddiskVolume1
System Locale:             en-us;English (United States)
Input Locale:              en-us;English (United States)
Time Zone:                 (UTC+07:00) Bangkok, Hanoi, Jakarta
Total Physical Memory:     16.085 MB
Available Physical Memory: 4.177 MB
Virtual Memory: Max Size:  25.813 MB
Virtual Memory: Available: 7.500 MB
Virtual Memory: In Use:    18.313 MB

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 | 304.21 | 0.98 |
| 40.000 | 860.25 | 4.85 |
| 80.000 | 2225.56 | 17.01 |

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| 0 | 56 | 0 (list rỗng) |
| 1 | 88 | +32 byte (4 slot) |
| 5 | 120 | +32 byte (4 slot) |
| 9 | 184 | +64 byte (8 slot) |
| 17 | 248 | +64 byte (8 slot) |
| 25 | 312 | +64 byte (8 slot) |
| 33 | 376 | +64 byte (8 slot) |

Vì sao append tính trung bình vẫn nhanh: vì phần lớn các lần append chỉ gán trực tiếp vào cuối mảng với chi phí O(1), các lần phải cấp phát mới và sao chép k phần tử (O(k)) xảy ra ngày càng ít đi khi list lớn lên, nên chi phí sao chép được chia đều cho nhiều lần append trước đó
