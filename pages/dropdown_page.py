from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class DropdownPage(BasePage):
    URL = "https://the-internet.herokuapp.com/dropdown"
    DROPDOWN = (By.ID, "dropdown")

    def load(self):
        self.open(self.URL)

    def select_by_text(self, text):
        select = Select(self.find(self.DROPDOWN))
        select.select_by_visible_text(text)

    def get_selected_text(self):
        select = Select(self.find(self.DROPDOWN))
        return select.first_selected_option.text