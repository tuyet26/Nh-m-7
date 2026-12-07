# Run Log - Tuần 9 (3 lần chạy liên tiếp)

- **Thư mục kiểm thử:** `C:\Users\sv\Downloads\Tuan-08`
- **File kiểm thử:** `test_dropdown.py` (3 test cases: mặc định dropdown, chọn Option 1 & Option 2, kiểm thử trường hợp giá trị/tùy chọn không hợp lệ)
- **Môi trường:** Windows, Python 3.13.15, pytest 9.2.0, pytest-html 4.2.0, Chrome

## Tổng hợp kết quả
- **Lần chạy thử ban đầu:** `1 failed, 2 passed in 16.97s` — lỗi `NoSuchWindowException: no such window: target window already closed` tại `test_dropdown_invalid_option_raises_error` do cửa sổ trình duyệt bị đóng/mất cửa sổ đích trước khi tìm phần tử.
- **3 lần chạy liên tiếp sau đó:** Cả 3 lần đều đạt **100% (`3 passed`)**, không có lỗi phát sinh.

## Lần chạy 1 — Đạt (`3 passed in 17.54s`)
- **Báo cáo HTML:** `C:\Users\sv\Downloads\Tuan-09\report_run_1.html`
- **Ghi nhận lỗi / nguyên nhân:** Không có lỗi.

```text
collected 3 items
test_dropdown.py ...                                                     [100%]
============================= 3 passed in 17.54s ==============================