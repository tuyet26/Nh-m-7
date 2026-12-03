from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckboxesPage(BasePage):
    URL = "https://the-internet.herokuapp.com/checkboxes"
    CHECKBOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")

    def load(self):
        self.open(self.URL)

    def get_checkboxes(self):
        self.find(self.CHECKBOXES)
        return self.driver.find_elements(*self.CHECKBOXES)

    def set_checked(self, index, desired_state):
        box = self.get_checkboxes()[index]
        if box.is_selected() != desired_state:
            box.click()

    def is_checked(self, index):
        return self.get_checkboxes()[index].is_selected()

