import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Letter_management import LetterManagement
from Utilities.utilities import USERNAME, PASSWORD


def test_new_letter_menu_options(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    letters = LetterManagement(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_letter_management_menu()
    time.sleep(3)
    assert letters.is_document_type_displayed()
    assert letters.is_search_displayed()

    letters.click_new_letter()
    time.sleep(2)
    assert letters.is_service_letter_option_displayed()
    assert letters.is_offer_letter_option_displayed()


def test_service_and_offer_letter_forms(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    letters = LetterManagement(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_letter_management_menu()
    time.sleep(3)

    letters.click_new_letter()
    time.sleep(2)
    letters.click_service_letter()
    time.sleep(3)
    assert "service letter" in letters.get_service_letter_heading_text().lower()

    letters.click_back_arrow()
    time.sleep(3)

    letters.click_new_letter()
    time.sleep(2)
    letters.click_offer_letter()
    time.sleep(3)
    assert "offer letter" in letters.get_offer_letter_heading_text().lower()
