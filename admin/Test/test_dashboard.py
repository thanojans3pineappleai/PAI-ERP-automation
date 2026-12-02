import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Utilities.utilities import USERNAME, PASSWORD


def test_dashboard_cards(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    assert dash_board.is_total_employee_displayed()
    assert dash_board.is_total_applicant_displayed()
    assert dash_board.is_today_attendance_displayed()
    assert dash_board.is_total_projects_displayed()


def test_notification_bell(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_notification_bell()
    time.sleep(2)

    assert dash_board.is_notifications_heading_displayed()


def test_compose_message_popup(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_compose_message()
    time.sleep(2)
    assert dash_board.is_compose_heading_displayed()

    dash_board.click_compose_cancel()
    time.sleep(2)
    assert dash_board.is_compose_heading_closed()
