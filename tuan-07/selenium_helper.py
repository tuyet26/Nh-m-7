"""
================================================================================
TIỆN ÍCH HỖ TRỢ SELENIUM WEBDRIVER (SELENIUM_HELPER.PY)
Tuần 7: Chờ đúng lúc (Waits) & Chức năng 2
================================================================================
"""
import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException

# Thư mục gốc và thư mục lưu ảnh minh chứng
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "anh")
os.makedirs(IMAGE_DIR, exist_ok=True)

# Danh sách URLs bài tập Tuần 7
URL_BASE = "https://the-internet.herokuapp.com"
URL_DYNAMIC_CONTROLS = f"{URL_BASE}/dynamic_controls"
URL_DYNAMIC_LOADING_1 = f"{URL_BASE}/dynamic_loading/1"
URL_DYNAMIC_LOADING_2 = f"{URL_BASE}/dynamic_loading/2"
URL_JS_ALERTS = f"{URL_BASE}/javascript_alerts"
URL_CONTEXT_MENU = f"{URL_BASE}/context_menu"
URL_NOTIFICATION = f"{URL_BASE}/notification_message_rendered"
URL_REDIRECTOR = f"{URL_BASE}/redirector"


def get_driver(headless: bool = True, window_size: tuple = (1280, 900)):
    """
    Khởi tạo trình duyệt Chrome với cấu hình tối ưu.
    :param headless: True nếu muốn chạy ngầm, False nếu muốn bật cửa sổ Chrome xem trực tiếp.
    :param window_size: Kích thước cửa sổ (width, height).
    """
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument(f"--window-size={window_size[0]},{window_size[1]}")
    options.add_argument("--log-level=3")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options)
    # Không lạm dụng implicitly_wait khi đang kiểm thử Explicit Waits
    driver.implicitly_wait(2)
    return driver


def save_evidence(driver, filename: str) -> str:
    """
    Chụp ảnh màn hình minh chứng và lưu vào thư mục anh/.
    :param driver: WebDriver hiện tại
    :param filename: Tên file ảnh (vd: tc01_cho_checkbox_xuat_hien_add.png)
    :return: Đường dẫn tương đối của file ảnh (vd: anh/tc01_cho_checkbox_xuat_hien_add.png)
    """
    if not filename.lower().endswith(".png"):
        filename += ".png"
    filepath = os.path.join(IMAGE_DIR, filename)
    try:
        time.sleep(0.5)  # Nghỉ nhẹ để giao diện render ổn định
        driver.save_screenshot(filepath)
        rel_path = os.path.join("anh", filename).replace("\\", "/")
        return rel_path
    except Exception as e:
        print(f"⚠️ Không thể lưu ảnh minh chứng {filename}: {e}")
        return ""


class CustomElementIsEnabled:
    """
    Điều kiện chờ tự viết (Custom Expected Condition) kiểm tra phần tử đã được enable.
    Sử dụng phương thức đặc biệt __call__(driver) theo chuẩn Selenium WebDriverWait.
    """
    def __init__(self, locator):
        self.locator = locator

    def __call__(self, driver):
        try:
            element = driver.find_element(*self.locator)
            if element.is_enabled():
                return element
            return False
        except (NoSuchElementException, StaleElementReferenceException):
            return False
