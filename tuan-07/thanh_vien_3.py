"""
================================================================================
BÀI TẬP KIỂM THỬ TỰ ĐỘNG TUẦN 7: CHỜ ĐÚNG LÚC (WAITS) & CHỨC NĂNG 2
THÀNH VIÊN 3: TẢI NỘI DUNG ĐỘNG (DYNAMIC LOADING) (TC07 - TC09)
Thực hiện: Tuấn
Trang kiểm thử: https://the-internet.herokuapp.com/dynamic_loading
================================================================================
Kiến thức lý thuyết:
- Dynamic Loading 1: Phần tử ẩn sẵn trong DOM (display: none).
- Dynamic Loading 2: Phần tử chưa hề tồn tại trong DOM (chèn qua AJAX).
- TimeoutException & pytest.raises: Bắt và xử lý ngoại lệ khi hết thời gian chờ.
- implicitly_wait: Cơ chế chờ ngầm định toàn cục so với Explicit Wait linh hoạt.
================================================================================
"""
import sys
import time
import pytest

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium_helper import get_driver, save_evidence, URL_DYNAMIC_LOADING_1, URL_DYNAMIC_LOADING_2


def run_tests(driver=None, keep_open=False, headless=True):
    close_after = False
    if driver is None:
        driver = get_driver(headless=headless)
        close_after = not keep_open

    results = []
    print("\n" + "=" * 75)
    print("🚀 BẮT ĐẦU CHẠY KIỂM THỬ - THÀNH VIÊN 3: TẢI NỘI DUNG ĐỘNG")
    print("   Thực hiện: Tuấn | Trang: /dynamic_loading/1 & /dynamic_loading/2")
    print("=" * 75)

    try:
        # ---------------------------------------------------------------------
        # TC07: Dynamic Loading 1 (Phần tử ẩn trong DOM - display: none)
        # ---------------------------------------------------------------------
        print("\n--- [TC07] Dynamic Loading 1: Chờ phần tử ẩn hiển thị ---")
        driver.get(URL_DYNAMIC_LOADING_1)
        start_btn = driver.find_element(By.CSS_SELECTOR, "#start button")
        start_btn.click()

        # Chờ loading spinner biến mất
        WebDriverWait(driver, 15).until(
            EC.invisibility_of_element_located((By.ID, "loading"))
        )
        # Chờ phần tử #finish hiển thị
        finish_elem = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )
        assert finish_elem.text.strip() == "Hello World!"
        img_tc07 = save_evidence(driver, "tc07_dynamic_loading_1_finish.png")
        print(f"✅ TC07 PASS - Text 'Hello World!' hiển thị. Ảnh: {img_tc07}")
        results.append({
            "id": "TC07",
            "name": "Dynamic Loading 1 (Phần tử ẩn sẵn trong DOM)",
            "condition": "EC.visibility_of_element_located",
            "status": "PASS",
            "image": img_tc07,
            "note": "Xác thực 'Hello World!' hiển thị thành công sau khi loading spinner ẩn."
        })

        # ---------------------------------------------------------------------
        # TC08: Dynamic Loading 2 (Phần tử chưa tồn tại trong DOM - AJAX)
        # ---------------------------------------------------------------------
        print("\n--- [TC08] Dynamic Loading 2: Chờ phần tử render vào DOM ---")
        driver.get(URL_DYNAMIC_LOADING_2)
        start_btn = driver.find_element(By.CSS_SELECTOR, "#start button")
        start_btn.click()

        # Chờ phần tử hiện diện trong DOM
        finish_elem2 = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "finish"))
        )
        # Chờ phần tử hiển thị rõ ràng
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )
        assert finish_elem2.text.strip() == "Hello World!"
        img_tc08 = save_evidence(driver, "tc08_dynamic_loading_2_finish.png")
        print(f"✅ TC08 PASS - Text 'Hello World!' xuất hiện trong DOM. Ảnh: {img_tc08}")
        results.append({
            "id": "TC08",
            "name": "Dynamic Loading 2 (Phần tử chưa có trong DOM)",
            "condition": "EC.presence_of_element_located",
            "status": "PASS",
            "image": img_tc08,
            "note": "Xác thực phần tử được tạo động qua AJAX xuất hiện thành công."
        })

        # ---------------------------------------------------------------------
        # TC09: Kiểm tra TimeoutException & So sánh implicitly_wait
        # ---------------------------------------------------------------------
        print("\n--- [TC09] Bắt ngoại lệ TimeoutException khi timeout quá ngắn ---")
        driver.get(URL_DYNAMIC_LOADING_1)
        driver.find_element(By.CSS_SELECTOR, "#start button").click()
        timeout_occurred = False
        try:
            WebDriverWait(driver, 1).until(
                EC.visibility_of_element_located((By.ID, "finish"))
            )
        except TimeoutException:
            timeout_occurred = True

        assert timeout_occurred, "Kỳ vọng nảy sinh TimeoutException khi chờ chỉ 1s!"
        print("✅ TC09 PASS - TimeoutException được bắt và xử lý chính xác theo quy chuẩn!")
        results.append({
            "id": "TC09",
            "name": "Bắt ngoại lệ TimeoutException & Implicit Wait",
            "condition": "TimeoutException handling",
            "status": "PASS",
            "image": "N/A (Ngoại lệ)",
            "note": "Ngoại lệ TimeoutException phát sinh chính xác khi thời gian chờ vượt quá giới hạn 1s."
        })

    finally:
        if close_after:
            driver.quit()

    return results


if __name__ == "__main__":
    run_tests(keep_open=False, headless=True)
