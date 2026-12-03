from pages.login_page import LoginPage


def test_login_success(driver):
    page = LoginPage(driver)
    page.load()
    page.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.get_flash_text()


def test_login_invalid_password(driver):
    page = LoginPage(driver)
    page.load()
    page.login("tomsmith", "WrongPassword")
    assert "Your password is invalid!" in page.get_flash_text()