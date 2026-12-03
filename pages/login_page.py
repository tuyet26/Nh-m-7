from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://the-internet.herokuapp.com/login"
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")

    def load(self):
        self.open(self.URL)

    def login(self, username, password):
        self.find(self.USERNAME_INPUT).clear()
        self.find(self.USERNAME_INPUT).send_keys(username)
        self.find(self.PASSWORD_INPUT).clear()
        self.find(self.PASSWORD_INPUT).send_keys(password)
        self.click(self.LOGIN_BUTTON)

    def get_flash_text(self):
        return self.find(self.FLASH_MESSAGE).text