import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    # Bỏ comment dòng dưới nếu muốn chạy ẩn cửa sổ trình duyệt khi test:
    # options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")

    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()