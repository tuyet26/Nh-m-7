# Ghi chú Tuần 08 - Nguyễn Minh Tuấn

## 1. Điều đã học trong tuần
- Viết các bài kiểm thử tự động cho chức năng Dropdown bằng Selenium + pytest theo mô hình Page Object (`DropdownPage`).
- Chạy toàn bộ bộ kiểm thử bằng một lệnh và xuất báo cáo dạng một file HTML duy nhất (`--html=... --self-contained-html`).

## 2. Trả lời câu hỏi phần đọc tài liệu
- **Vì sao nên tạo báo cáo dạng một file HTML duy nhất khi gửi cho người khác?**
  Vì `--self-contained-html` nhúng sẵn CSS/tài nguyên cần thiết vào một file `.html`, gửi qua chat/GitHub không bị vỡ giao diện hay thiếu file đính kèm.
- **Chọn theo chữ hiển thị (`select_by_visible_text`) và theo giá trị (`select_by_value`) khác nhau thế nào?**
  `select_by_visible_text` khớp nội dung chữ người dùng nhìn thấy trên giao diện, còn `select_by_value` khớp thuộc tính `value` của thẻ `<option>` trong HTML (hữu ích khi nhãn hiển thị đổi ngôn ngữ hoặc định dạng nhưng `value` giữ nguyên).
- **Có thể gom phần mở và đóng trình duyệt vào một chỗ dùng chung không?**
  Có, dùng `@pytest.fixture` (như `driver` trong `conftest.py` với `yield` và `driver.quit()`) để dùng chung và tự dọn dẹp sau mỗi bài test.

## 3. Việc dùng AI (nếu có)
- **Đã hỏi gì:** Cách viết Page Object cho thẻ `<select>` và xuất báo cáo `pytest-html` gọn một file.
- **Đúng / sai / hiểu thêm:** Câu trả lời đúng về cách dùng lớp `Select` và cờ `--self-contained-html`; qua đó hiểu rõ hơn việc tách locator/thao tác trang sang `pages/` giúp dễ sửa khi giao diện đổi.

## 4. Bài kiểm thử còn lỗi hoặc chưa ổn định
- Hiện tại các bài test dropdown chạy ổn định; cần tiếp tục rà soát các bài test khác của team để xử lý triệt để ở Tuần 9.