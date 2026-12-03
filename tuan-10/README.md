# Web Automation Testing - the-internet

## Cài đặt thư viện
pip install -r requirements.txt

## Chạy toàn bộ bài kiểm thử và tạo báo cáo
pytest --html=reports/report.html --self-contained-html

## Chạy riêng từng chức năng
pytest tests/test_login.py -v
pytest tests/test_dropdown.py -v
pytest tests/test_checkboxes.py -v