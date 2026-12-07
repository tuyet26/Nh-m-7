from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class DropdownPage:
    URL = "https://the-internet.herokuapp.com/dropdown"
    DROPDOWN = (By.ID, "dropdown")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(self.DROPDOWN))
        return self

    def _select(self):
        element = self.wait.until(EC.element_to_be_clickable(self.DROPDOWN))
        return Select(element)

    def select_by_visible_text(self, text):
        self._select().select_by_visible_text(text)

    def select_by_value(self, value):
        self._select().select_by_value(value)

    def get_selected_text(self):
        return self._select().first_selected_option.text.strip()

    def get_selected_value(self):
        return self._select().first_selected_option.get_attribute("value")

    def get_all_option_texts(self):
        return [opt.text.strip() for opt in self._select().options]