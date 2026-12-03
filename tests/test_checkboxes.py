from pages.checkboxes_page import CheckboxesPage


def test_toggle_checkboxes(driver):
    page = CheckboxesPage(driver)
    page.load()
    page.set_checked(0, True)
    page.set_checked(1, False)
    assert page.is_checked(0) is True
    assert page.is_checked(1) is False