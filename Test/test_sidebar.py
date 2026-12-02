import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Utilities.utilities import USERNAME, PASSWORD


def test_sidebar_navigation(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_employees_menu()
    time.sleep(3)
    assert "/employees" in driver.current_url

    dash_board.click_leaves_menu()
    time.sleep(3)
    assert "/leave" in driver.current_url

    dash_board.click_projects_menu()
    time.sleep(3)
    assert "/projects" in driver.current_url

    dash_board.click_letter_management_menu()
    time.sleep(3)
    assert "/letter-management" in driver.current_url

    dash_board.click_settings_menu()
    time.sleep(3)
    assert "/settings" in driver.current_url

    dash_board.click_dashboard_menu()
    time.sleep(3)
    assert "/dashboard" in driver.current_url
