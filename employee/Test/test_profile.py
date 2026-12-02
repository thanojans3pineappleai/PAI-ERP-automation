import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard


def open_profile(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_profile()
    time.sleep(3)
    return dash_board


def test_profile_card(driver):
    dash_board = open_profile(driver)

    assert dash_board.is_employee_id_displayed()


def test_upload_document(driver):
    dash_board = open_profile(driver)

    assert dash_board.is_upload_document_displayed()


def test_reporting_structure(driver):
    dash_board = open_profile(driver)
    before = driver.page_source

    dash_board.click_reporting_structure()
    time.sleep(3)

    assert driver.page_source != before


def test_rules_and_regulations(driver):
    dash_board = open_profile(driver)
    before = driver.page_source

    dash_board.click_rules_and_regulations()
    time.sleep(3)

    assert driver.page_source != before
