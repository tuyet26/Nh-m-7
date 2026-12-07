import pytest
from DropdownPage import DropdownPage


def test_dropdown_default_option(driver):
    page = DropdownPage(driver).open()
    assert page.get_selected_text() == "Please select an option"
    assert page.get_all_option_texts() == [
        "Please select an option",
        "Option 1",
        "Option 2",
    ]


def test_dropdown_select_option_1_and_2(driver):
    page = DropdownPage(driver).open()

    page.select_by_visible_text("Option 1")
    assert page.get_selected_text() == "Option 1"
    assert page.get_selected_value() == "1"

    page.select_by_value("2")
    assert page.get_selected_text() == "Option 2"
    assert page.get_selected_value() == "2"


def test_dropdown_invalid_option_raises_error(driver):
    page = DropdownPage(driver).open()
    with pytest.raises(Exception):
        page.select_by_visible_text("Option 999")