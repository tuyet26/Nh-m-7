# 🧪 BÀI TẬP KIỂM THỬ TỰ ĐỘNG TUẦN 7: CHỜ ĐÚNG LÚC (WAITS) & CHỨC NĂNG 2
**Môn học**: Kiểm thử phần mềm tự động (Automation Testing)  
**Nhánh Git**: `week-07` | **Ngôn ngữ**: Python 3.12 | **Thư viện**: Selenium 4.x, Pytest  
**Trọng tâm giao việc**: **Thành viên 1 (Đỗ Đình Việt)** - *Thực hiện chuẩn 100% theo nội dung phân công trong ảnh minh chứng*

---

## 📁 Cấu trúc thư mục dự án

```text
d:\tuan7\
│
├── anh/                                       # Thư mục lưu ảnh minh chứng kiểm thử
│   ├── tvien1.jpg                             # [Ảnh gốc 1] Nội dung phân công Thành viên 1 (Lý thuyết & TC01)
│   ├── tv1.jpg                                # [Ảnh gốc 2] Nội dung phân công Thành viên 1 (TC02 & TC03)
│   ├── tc01_cho_checkbox_xuat_hien_add.png     # [Minh chứng thực tế] Checkbox xuất hiện sau khi nhấn Add
│   ├── tc02_cho_checkbox_bi_xoa_remove.png     # [Minh chứng thực tế] Checkbox bị xóa sau khi nhấn Remove
│   ├── tc03_cho_thong_bao_trang_thai.png      # [Minh chứng thực tế] Thông báo 'It's back!' xuất hiện
│   ├── tc04_enable_input.png                  # Bật ô input bằng nút Enable
│   ├── tc05_custom_wait_enabled.png           # Custom wait condition (__call__)
│   ├── tc06_input_disabled_with_value.png     # Nhập dữ liệu và vô hiệu hóa ô input
│   ├── tc07_dynamic_loading_1_finish.png      # Dynamic Loading 1 (Hidden element)
│   ├── tc08_dynamic_loading_2_finish.png      # Dynamic Loading 2 (Rendered element)
│   ├── tc10_js_alert_accepted.png             # Chấp nhận JS Alert
│   ├── tc11_js_confirm_dismissed.png          # Từ chối JS Confirm
│   ├── tc12_js_prompt_sent.png                # Gửi text vào JS Prompt
│   ├── tc13_context_menu_success.png          # Chuột phải (context_click)
│   ├── tc14_notification_staleness.png        # Thông báo ngẫu nhiên & staleness_of
│   └── tc15_redirect_and_back.png             # Chuyển hướng & back()
│
├── selenium_helper.py                        # Tiện ích khởi tạo WebDriver & lưu ảnh
├── thanh_vien_1.py                           # [TRỌNG TÂM] Mã nguồn TC01 - TC03 (Thành viên 1 - Đỗ Đình Việt)
├── thanh_vien_2.py                           # Mã nguồn TC04 - TC06 (Thành viên 2 - Nam)
├── thanh_vien_3.py                           # Mã nguồn TC07 - TC09 (Thành viên 3 - Tuấn)
├── thanh_vien_4.py                           # Mã nguồn TC10 - TC13 (Thành viên 4 - Tuyết)
├── thanh_vien_5.py                           # Mã nguồn TC14 - TC19 (Thành viên 5 - Hiếu)
│
├── run_all.py                                # Điều phối chạy kiểm thử & tự động xuất báo cáo
├── BAO_CAO_THANH_VIEN_1.html                 # [Báo cáo HTML] Giao diện trực quan riêng cho Thành viên 1
├── BAO_CAO_THANH_VIEN_1.md                   # [Báo cáo MD] Báo cáo chi tiết riêng cho Thành viên 1
├── BAO_CAO_TONG_HOP_TUAN_7.html              # [Báo cáo HTML] Báo cáo tổng hợp toàn nhóm (19 TCs)
├── BAO_CAO_TONG_HOP_TUAN_7.md                # [Báo cáo MD] Báo cáo tổng hợp toàn nhóm
├── HUONG_DAN_CHI_TIET.md                     # Tài liệu hướng dẫn chuyên sâu từ A-Z & câu hỏi vấn đáp
├── tviemn.txt                                # Danh sách phân công thành viên
└── README.md                                 # Hướng dẫn nhanh dự án
```

---

## 👥 Danh sách phân công & Trạng thái kết quả

| Thành viên | Họ và tên | Chuyên đề phân công | Test Cases | Kết quả | Tỷ lệ PASS |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **TV1** | **Đỗ Đình Việt** | **Explicit Wait cơ bản (Thêm/Xóa Checkbox, Thông báo)** | **TC01 - TC03** | **✅ PASS** | **100% (3/3)** |
| **TV2** | Nam | Điều khiển động nâng cao (Ô Input, Custom Wait Condition) | TC04 - TC06 | **✅ PASS** | **100% (3/3)** |
| **TV3** | Tuấn | Tải nội dung động (Hidden vs Rendered Elements, Exceptions) | TC07 - TC09 | **✅ PASS** | **100% (3/3)** |
| **TV4** | Tuyết | Hộp thoại JavaScript & Chuột phải (ActionChains) | TC10 - TC13 | **✅ PASS** | **100% (4/4)** |
| **TV5** | Hiếu | Thông báo ngẫu nhiên, Chuyển hướng & Appium Swag Labs | TC14 - TC19 | **✅ PASS** | **100% (6/6)** |

---

## 🚀 Hướng dẫn thực thi

### 1. Chạy riêng bài làm của Thành viên 1 (Đỗ Đình Việt)
```powershell
# Chạy trực tiếp Python:
python thanh_vien_1.py

# Hoặc chạy kiểm thử chuẩn Pytest:
pytest thanh_vien_1.py -v
```

### 2. Chạy tổng hợp toàn bộ 5 Thành viên & Tự động xuất báo cáo
```powershell
python run_all.py
```

### 3. Xem báo cáo kết quả
- Mở file [`BAO_CAO_THANH_VIEN_1.html`](BAO_CAO_THANH_VIEN_1.html) để xem báo cáo đẹp mắt, đầy đủ thống kê và ảnh chụp minh chứng cho bài làm của Thành viên 1.
- Mở file [`BAO_CAO_TONG_HOP_TUAN_7.html`](BAO_CAO_TONG_HOP_TUAN_7.html) để nộp báo cáo tổng thể toàn nhóm.
  d:\tuan7\
│
├── anh/                                       # Thư mục lưu ảnh minh chứng kiểm thử
│   ├── tvien1.jpg                             # [Ảnh gốc 1] Nội dung phân công Thành viên 1 (Lý thuyết & TC01)
│   ├── tv1.jpg                                # [Ảnh gốc 2] Nội dung phân công Thành viên 1 (TC02 & TC03)
│   ├── tc01_cho_checkbox_xuat_hien_add.png     # [Minh chứng thực tế] Checkbox xuất hiện sau khi nhấn Add
│   ├── tc02_cho_checkbox_bi_xoa_remove.png     # [Minh chứng thực tế] Checkbox bị xóa sau khi nhấn Remove
│   ├── tc03_cho_thong_bao_trang_thai.png      # [Minh chứng thực tế] Thông báo 'It's back!' xuất hiện
│   ├── tc04_enable_input.png                  # Bật ô input bằng nút Enable
│   ├── tc05_custom_wait_enabled.png           # Custom wait condition (__call__)
│   ├── tc06_input_disabled_with_value.png     # Nhập dữ liệu và vô hiệu hóa ô input
│   ├── tc07_dynamic_loading_1_finish.png      # Dynamic Loading 1 (Hidden element)
│   ├── tc08_dynamic_loading_2_finish.png      # Dynamic Loading 2 (Rendered element)
│   ├── tc10_js_alert_accepted.png             # Chấp nhận JS Alert
│   ├── tc11_js_confirm_dismissed.png          # Từ chối JS Confirm
│   ├── tc12_js_prompt_sent.png                # Gửi text vào JS Prompt
│   ├── tc13_context_menu_success.png          # Chuột phải (context_click)
│   ├── tc14_notification_staleness.png        # Thông báo ngẫu nhiên & staleness_of
│   └── tc15_redirect_and_back.png             # Chuyển hướng & back()
│
├── selenium_helper.py                        # Tiện ích khởi tạo WebDriver & lưu ảnh
├── thanh_vien_1.py                           # [TRỌNG TÂM] Mã nguồn TC01 - TC03 (Thành viên 1 - Đỗ Đình Việt)
├── thanh_vien_2.py                           # Mã nguồn TC04 - TC06 (Thành viên 2 - Nam)
├── thanh_vien_3.py                           # Mã nguồn TC07 - TC09 (Thành viên 3 - Tuấn)
├── thanh_vien_4.py                           # Mã nguồn TC10 - TC13 (Thành viên 4 - Tuyết)
├── thanh_vien_5.py                           # Mã nguồn TC14 - TC19 (Thành viên 5 - Hiếu)
│
├── run_all.py                                # Điều phối chạy kiểm thử & tự động xuất báo cáo
├── BAO_CAO_THANH_VIEN_1.html                 # [Báo cáo HTML] Giao diện trực quan riêng cho Thành viên 1
├── BAO_CAO_THANH_VIEN_1.md                   # [Báo cáo MD] Báo cáo chi tiết riêng cho Thành viên 1
├── BAO_CAO_TONG_HOP_TUAN_7.html              # [Báo cáo HTML] Báo cáo tổng hợp toàn nhóm (19 TCs)
├── BAO_CAO_TONG_HOP_TUAN_7.md                # [Báo cáo MD] Báo cáo tổng hợp toàn nhóm
├── HUONG_DAN_CHI_TIET.md                     # Tài liệu hướng dẫn chuyên sâu từ A-Z & câu hỏi vấn đáp
├── tviemn.txt                                # Danh sách phân công thành viên
└── README.md                                 # Hướng dẫn nhanh dự án👥 Danh sách phân công & Trạng thái kết quả
Thành viên	Họ và tên	Chuyên đề phân công	Test Cases	Kết quả	Tỷ lệ PASS
TV1	Đỗ Đình Việt	Explicit Wait cơ bản (Thêm/Xóa Checkbox, Thông báo)	TC01 - TC03	✅ PASS	100% (3/3)
TV2	Nam	Điều khiển động nâng cao (Ô Input, Custom Wait Condition)	TC04 - TC06	✅ PASS	100% (3/3)
TV3	Tuấn	Tải nội dung động (Hidden vs Rendered Elements, Exceptions)	TC07 - TC09	✅ PASS	100% (3/3)
TV4	Tuyết	Hộp thoại JavaScript & Chuột phải (ActionChains)	TC10 - TC13	✅ PASS	100% (4/4)
TV5	Hiếu	Thông báo ngẫu nhiên, Chuyển hướng & Appium Swag Labs	TC14 - TC19	✅ PASS	100% (6/6)
🚀 Hướng dẫn thực thi
1. Chạy riêng bài làm của Thành viên 1 (Đỗ Đình Việt)
powershell
# Chạy trực tiếp Python:
python thanh_vien_1.py
# Hoặc chạy kiểm thử chuẩn Pytest:
pytest thanh_vien_1.py -v
2. Chạy tổng hợp toàn bộ 5 Thành viên & Tự động xuất báo cáo
powershell
python run_all.py
3. Xem báo cáo kết quả
Mở file BAO_CAO_THANH_VIEN_1.html để xem báo cáo đẹp mắt, đầy đủ thống kê và ảnh chụp minh chứng cho bài làm của Thành viên 1.
Mở file BAO_CAO_TONG_HOP_TUAN_7.html để nộp báo cáo tổng thể toàn nhóm.
