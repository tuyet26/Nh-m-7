"""
================================================================================
BÀI TẬP KIỂM THỬ TỰ ĐỘNG TUẦN 7: CHỜ ĐÚNG LÚC (WAITS) & CHỨC NĂNG 2
THÀNH VIÊN 2: ĐIỀU KHIỂN ĐỘNG NÂNG CAO (DYNAMIC CONTROLS INPUT) (TC04 - TC06)
Thực hiện: Nam
Trang kiểm thử: https://the-internet.herokuapp.com/dynamic_controls
================================================================================
Kiến thức lý thuyết:
- element_to_be_clickable: chờ phần tử sẵn sàng để tương tác.
- is_enabled: kiểm tra trạng thái kích hoạt/vô hiệu hóa của ô input.
- Điều kiện chờ tự viết (__call__): tạo Custom Expected Condition kế thừa cơ chế polling của WebDriverWait.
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
from selenium_helper import get_driver, save_evidence, URL_DYNAMIC_CONTROLS, CustomElementIsEnabled


def run_tests(driver=None, keep_open=False, headless=True):
    close_after = False
    if driver is None:
        driver = get_driver(headless=headless)
        close_after = not keep_open

    results = []
    print("\n" + "=" * 75)
    print("🚀 BẮT ĐẦU CHẠY KIỂM THỬ - THÀNH VIÊN 2: ĐIỀU KHIỂN ĐỘNG NÂNG CAO")
    print("   Thực hiện: Nam | Trang: /dynamic_controls")
    print("=" * 75)

    try:
        driver.get(URL_DYNAMIC_CONTROLS)
        time.sleep(1)

        # ---------------------------------------------------------------------
        # TC04: Bật ô Input bằng nút Enable (element_to_be_clickable)
        # ---------------------------------------------------------------------
        print("\n--- [TC04] Bật ô Input bằng nút Enable ---")
        input_elem = driver.find_element(By.CSS_SELECTOR, "#input-example input")
        assert not input_elem.is_enabled(), "Tiền điều kiện: Ô input ban đầu phải bị vô hiệu hóa (disabled)!"

        enable_btn = driver.find_element(By.CSS_SELECTOR, "#input-example button")
        enable_btn.click()

        # Chờ nút bấm chuyển trạng thái có thể click hoặc message xuất hiện
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element((By.ID, "message"), "It's enabled!")
        )
        assert input_elem.is_enabled(), "Lỗi: Ô input chưa được kích hoạt sau khi nhấn Enable!"
        img_tc04 = save_evidence(driver, "tc04_enable_input.png")
        print(f"✅ TC04 PASS - Ô input đã được bật thành công. Ảnh: {img_tc04}")
        results.append({
            "id": "TC04",
            "name": "Bật ô Input bằng nút Enable",
            "condition": "EC.text_to_be_present_in_element",
            "status": "PASS",
            "image": img_tc04,
            "note": "Ô input được enable thành công sau thông báo 'It's enabled!'."
        })

        # ---------------------------------------------------------------------
        # TC05: Sử dụng điều kiện chờ tự viết (__call__) kiểm tra is_enabled
        # ---------------------------------------------------------------------
        print("\n--- [TC05] Áp dụng Custom Expected Condition (__call__) ---")
        custom_wait = CustomElementIsEnabled((By.CSS_SELECTOR, "#input-example input"))
        enabled_input = WebDriverWait(driver, 10).until(custom_wait)
        assert enabled_input is not False and enabled_input.is_enabled()
        img_tc05 = save_evidence(driver, "tc05_custom_wait_enabled.png")
        print(f"✅ TC05 PASS - Custom Expected Condition hoạt động chính xác. Ảnh: {img_tc05}")
        results.append({
            "id": "TC05",
            "name": "Custom Wait Condition (__call__) kiểm tra is_enabled",
            "condition": "CustomElementIsEnabled.__call__",
            "status": "PASS",
            "image": img_tc05,
            "note": "Điều kiện tự viết qua phương thức __call__ hoạt động chính xác."
        })

        # ---------------------------------------------------------------------
        # TC06: Nhập dữ liệu vào ô Input (send_keys) và tắt lại (Disable)
        # ---------------------------------------------------------------------
        print("\n--- [TC06] Nhập dữ liệu và vô hiệu hóa ô Input ---")
        test_text = "Automation Testing Week 7"
        input_elem.clear()
        input_elem.send_keys(test_text)
        assert input_elem.get_attribute("value") == test_text

        # Nhấn Disable
        disable_btn = driver.find_element(By.CSS_SELECTOR, "#input-example button")
        disable_btn.click()
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element((By.ID, "message"), "It's disabled!")
        )
        assert not input_elem.is_enabled()
        img_tc06 = save_evidence(driver, "tc06_input_disabled_with_value.png")
        print(f"✅ TC06 PASS - Nhập text và disable ô input thành công. Ảnh: {img_tc06}")
        results.append({
            "id": "TC06",
            "name": "Nhập dữ liệu send_keys và vô hiệu hóa ô Input",
            "condition": "EC.text_to_be_present_in_element",
            "status": "PASS",
            "image": img_tc06,
            "note": f"Dữ liệu '{test_text}' đã nhập và ô input đã vô hiệu hóa trở lại."
        })

    finally:
        if close_after:
            driver.quit()

    return results


if __name__ == "__main__":
    run_tests(keep_open=False, headless=True)
