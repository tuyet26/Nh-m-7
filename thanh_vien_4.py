"""
================================================================================
BÀI TẬP KIỂM THỬ TỰ ĐỘNG TUẦN 7: CHỜ ĐÚNG LÚC (WAITS) & CHỨC NĂNG 2
THÀNH VIÊN 4: HỘP THOẠI JAVASCRIPT & CHUỘT PHẢI (TC10 - TC13)
Thực hiện: Tuyết
Trang kiểm thử: /javascript_alerts & /context_menu
================================================================================
Kiến thức lý thuyết:
- EC.alert_is_present: chờ popup alert của trình duyệt xuất hiện.
- switch_to.alert: chuyển ngữ cảnh điều khiển sang cửa sổ Alert.
- text, accept(), dismiss(), send_keys(): các phương thức tương tác với Alert/Confirm/Prompt.
- ActionChains: thực hiện các thao tác người dùng nâng cao như chuột phải (context_click).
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
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium_helper import get_driver, save_evidence, URL_JS_ALERTS, URL_CONTEXT_MENU


def run_tests(driver=None, keep_open=False, headless=True):
    close_after = False
    if driver is None:
        driver = get_driver(headless=headless)
        close_after = not keep_open

    results = []
    print("\n" + "=" * 75)
    print("🚀 BẮT ĐẦU CHẠY KIỂM THỬ - THÀNH VIÊN 4: JS ALERTS & ACTION CHAINS")
    print("   Thực hiện: Tuyết | Trang: /javascript_alerts & /context_menu")
    print("=" * 75)

    try:
        driver.get(URL_JS_ALERTS)
        time.sleep(1)

        # ---------------------------------------------------------------------
        # TC10: JS Alert cơ bản (alert_is_present, text, accept)
        # ---------------------------------------------------------------------
        print("\n--- [TC10] Xử lý JS Alert (Chấp nhận Alert) ---")
        btn_alert = driver.find_element(By.XPATH, "//button[contains(text(), 'Click for JS Alert')]")
        btn_alert.click()
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert alert.text == "I am a JS Alert"
        alert.accept()

        result = driver.find_element(By.ID, "result")
        assert "You successfully clicked an alert" in result.text
        img_tc10 = save_evidence(driver, "tc10_js_alert_accepted.png")
        print(f"✅ TC10 PASS - JS Alert được xử lý. Ảnh: {img_tc10}")
        results.append({
            "id": "TC10",
            "name": "Xử lý JS Alert (alert_is_present & accept)",
            "condition": "EC.alert_is_present",
            "status": "PASS",
            "image": img_tc10,
            "note": "Alert được phát hiện và chấp nhận thành công."
        })

        # ---------------------------------------------------------------------
        # TC11: JS Confirm (dismiss & accept)
        # ---------------------------------------------------------------------
        print("\n--- [TC11] Xử lý JS Confirm (Từ chối Dismiss) ---")
        btn_confirm = driver.find_element(By.XPATH, "//button[contains(text(), 'Click for JS Confirm')]")
        btn_confirm.click()
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert alert.text == "I am a JS Confirm"
        alert.dismiss()  # Bấm Cancel

        result = driver.find_element(By.ID, "result")
        assert "You clicked: Cancel" in result.text
        img_tc11 = save_evidence(driver, "tc11_js_confirm_dismissed.png")
        print(f"✅ TC11 PASS - JS Confirm Dismiss thành công. Ảnh: {img_tc11}")
        results.append({
            "id": "TC11",
            "name": "Xử lý JS Confirm (dismiss)",
            "condition": "EC.alert_is_present",
            "status": "PASS",
            "image": img_tc11,
            "note": "Confirm dialog được từ chối (Cancel) thành công."
        })

        # ---------------------------------------------------------------------
        # TC12: JS Prompt (send_keys & accept)
        # ---------------------------------------------------------------------
        print("\n--- [TC12] Xử lý JS Prompt (send_keys nhập dữ liệu) ---")
        btn_prompt = driver.find_element(By.XPATH, "//button[contains(text(), 'Click for JS Prompt')]")
        btn_prompt.click()
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        input_msg = "Kiem Thu Tu Dong Tuan 7"
        alert.send_keys(input_msg)
        alert.accept()

        result = driver.find_element(By.ID, "result")
        assert input_msg in result.text
        img_tc12 = save_evidence(driver, "tc12_js_prompt_sent.png")
        print(f"✅ TC12 PASS - JS Prompt send_keys thành công. Ảnh: {img_tc12}")
        results.append({
            "id": "TC12",
            "name": "Xử lý JS Prompt (send_keys & accept)",
            "condition": "EC.alert_is_present",
            "status": "PASS",
            "image": img_tc12,
            "note": f"Nhập dữ liệu '{input_msg}' vào prompt thành công."
        })

        # ---------------------------------------------------------------------
        # TC13: Click chuột phải (ActionChains context_click) & đóng Alert
        # ---------------------------------------------------------------------
        print("\n--- [TC13] Click chuột phải (context_click) tại /context_menu ---")
        driver.get(URL_CONTEXT_MENU)
        hot_spot = driver.find_element(By.ID, "hot-spot")

        actions = ActionChains(driver)
        actions.context_click(hot_spot).perform()

        WebDriverWait(driver, 5).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert "You selected a context menu" in alert.text
        alert.accept()
        img_tc13 = save_evidence(driver, "tc13_context_menu_success.png")
        print(f"✅ TC13 PASS - Chuột phải context_click thành công. Ảnh: {img_tc13}")
        results.append({
            "id": "TC13",
            "name": "Chuột phải context_click bằng ActionChains",
            "condition": "ActionChains.context_click & EC.alert_is_present",
            "status": "PASS",
            "image": img_tc13,
            "note": "Sự kiện chuột phải được kích hoạt và alert được xử lý."
        })

    finally:
        if close_after:
            driver.quit()

    return results


if __name__ == "__main__":
    run_tests(keep_open=False, headless=True)
