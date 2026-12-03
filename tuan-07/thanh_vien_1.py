"""
================================================================================
THÀNH VIÊN 1: EXPLICIT WAIT CƠ BẢN (TC01 - TC03)
Họ và tên: Đỗ Đình Việt | Trang: /dynamic_controls
================================================================================
- TC01: Chờ checkbox xuất hiện sau khi nhấn Add (EC.visibility_of_element_located)
- TC02: Chờ checkbox bị xóa sau khi nhấn Remove (EC.invisibility_of_element_located)
- TC03: Chờ thông báo 'It's back!' sau thao tác (EC.text_to_be_present_in_element)
================================================================================
"""
import sys
import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium_helper import get_driver, save_evidence, URL_DYNAMIC_CONTROLS

# Hỗ trợ UTF-8 console trên Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BTN_LOCATOR = (By.CSS_SELECTOR, "#checkbox-example button")
CB_LOCATOR = (By.ID, "checkbox")
MSG_LOCATOR = (By.ID, "message")


def ensure_state(driver, target_btn_text: str):
    """Đảm bảo tiền điều kiện: đưa nút bấm về 'Add' hoặc 'Remove'."""
    if "dynamic_controls" not in driver.current_url:
        driver.get(URL_DYNAMIC_CONTROLS)
    btn = driver.find_element(*BTN_LOCATOR)
    if btn.text.strip().lower() != target_btn_text.lower():
        btn.click()
        cond = (EC.invisibility_of_element_located(CB_LOCATOR)
                if target_btn_text.lower() == "add"
                else EC.visibility_of_element_located(CB_LOCATOR))
        WebDriverWait(driver, 10).until(cond)


def _tc01(driver):
    """Thực thi TC01: Chờ checkbox xuất hiện (Add)"""
    ensure_state(driver, "add")
    driver.find_element(*BTN_LOCATOR).click()
    t0 = time.time()
    elem = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(CB_LOCATOR))
    dur = round(time.time() - t0, 2)
    assert elem.is_displayed(), "Checkbox chưa hiển thị!"
    img = save_evidence(driver, "tc01_cho_checkbox_xuat_hien_add.png")
    print(f"✅ TC01 PASS ({dur}s): Checkbox xuất hiện sau Add. Ảnh: {img}")
    return {"id": "TC01", "name": "Chờ checkbox xuất hiện sau khi nhấn Add",
            "condition": "EC.visibility_of_element_located", "status": "PASS",
            "duration": dur, "image": img, "note": f"Checkbox xuất hiện sau {dur}s."}


def _tc02(driver):
    """Thực thi TC02: Chờ checkbox bị xóa (Remove)"""
    ensure_state(driver, "remove")
    driver.find_element(*BTN_LOCATOR).click()
    t0 = time.time()
    ok = WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(CB_LOCATOR))
    dur = round(time.time() - t0, 2)
    assert ok, "Checkbox chưa biến mất!"
    img = save_evidence(driver, "tc02_cho_checkbox_bi_xoa_remove.png")
    print(f"✅ TC02 PASS ({dur}s): Checkbox đã bị xóa sau Remove. Ảnh: {img}")
    return {"id": "TC02", "name": "Chờ checkbox bị xóa sau khi nhấn Remove",
            "condition": "EC.invisibility_of_element_located", "status": "PASS",
            "duration": dur, "image": img, "note": f"Checkbox biến mất sau {dur}s."}


def _tc03(driver):
    """Thực thi TC03: Chờ thông báo trạng thái 'It's back!'"""
    ensure_state(driver, "add")
    driver.find_element(*BTN_LOCATOR).click()
    t0 = time.time()
    WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(MSG_LOCATOR, "It's back!"))
    dur = round(time.time() - t0, 2)
    msg = driver.find_element(*MSG_LOCATOR).text.strip()
    assert msg == "It's back!", f"Thông báo không đúng: {msg}"
    img = save_evidence(driver, "tc03_cho_thong_bao_trang_thai.png")
    print(f"✅ TC03 PASS ({dur}s): Thông báo '{msg}' xuất hiện. Ảnh: {img}")
    return {"id": "TC03", "name": "Chờ thông báo trạng thái sau khi thao tác",
            "condition": "EC.text_to_be_present_in_element", "status": "PASS",
            "duration": dur, "image": img, "note": f"Thông báo '{msg}' xuất hiện sau {dur}s."}


# =============================================================================
# CHẠY ĐỘC LẬP / TỔNG HỢP (RUN_ALL.PY)
# =============================================================================
def run_tests(driver=None, keep_open=False, headless=True):
    drv = driver or get_driver(headless=headless)
    drv.get(URL_DYNAMIC_CONTROLS)
    close_after = (driver is None) and not keep_open
    print("\n" + "=" * 65)
    print("🚀 BẮT ĐẦU KIỂM THỬ - THÀNH VIÊN 1: ĐỖ ĐÌNH VIỆT (TC01 - TC03)")
    print("=" * 65)
    try:
        results = [_tc01(drv), _tc02(drv), _tc03(drv)]
        print(f"🎉 Hoàn thành: 3/3 Test Cases PASS (100%)\n")
        return results
    finally:
        if close_after:
            drv.quit()


# =============================================================================
# TƯƠNG THÍCH PYTEST (pytest thanh_vien_1.py -v)
# =============================================================================
@pytest.fixture(scope="module")
def driver():
    drv = get_driver(headless=True)
    drv.get(URL_DYNAMIC_CONTROLS)
    yield drv
    drv.quit()


def test_tc01_cho_checkbox_xuat_hien_add(driver):
    _tc01(driver)


def test_tc02_cho_checkbox_bi_xoa_remove(driver):
    _tc02(driver)


def test_tc03_cho_thong_bao_trang_thai(driver):
    _tc03(driver)


if __name__ == "__main__":
    run_tests(keep_open=False, headless=True)
