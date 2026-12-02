import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Attendance import Attendance
from Utilities.utilities import USERNAME, PASSWORD, EMPLOYEE_NAME


def test_attendance_page(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    attendance = Attendance(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_attendance_view_all()
    time.sleep(3)

    assert "attendance" in attendance.get_heading_text().lower()
    assert attendance.is_present_displayed()
    assert attendance.is_late_displayed()
    assert attendance.is_absent_displayed()


def test_attendance_search_and_clear_filters(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    attendance = Attendance(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_attendance_view_all()
    time.sleep(3)

    attendance.enter_search(EMPLOYEE_NAME)
    time.sleep(3)
    assert EMPLOYEE_NAME.lower() in attendance.get_first_employee_name().lower()

    attendance.click_clear_filters()
    time.sleep(3)
    assert attendance.get_first_employee_name() != ""
