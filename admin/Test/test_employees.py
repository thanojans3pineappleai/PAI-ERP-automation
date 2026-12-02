import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Employees import Employees
from Utilities.utilities import USERNAME, PASSWORD, EMPLOYEE_NAME


def test_employee_tabs(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    employees = Employees(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_employees_menu()
    time.sleep(3)
    assert "current employee" in employees.get_current_heading_text().lower()

    employees.click_former_tab()
    time.sleep(3)

    employees.click_current_tab()
    time.sleep(3)
    assert "current employee" in employees.get_current_heading_text().lower()
    assert employees.is_first_emp_id_displayed()


def test_employee_search(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    employees = Employees(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_employees_menu()
    time.sleep(3)
    first_id_before = employees.get_first_emp_id()

    employees.enter_search(EMPLOYEE_NAME)
    time.sleep(3)

    assert employees.get_first_emp_id() != first_id_before


def test_employee_filter(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    employees = Employees(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_employees_menu()
    time.sleep(3)

    employees.click_filter_icon()
    time.sleep(2)
    assert employees.is_designation_option_displayed()

    employees.click_designation_option()
    time.sleep(3)
    assert employees.is_first_emp_id_displayed()


def test_new_employee_button(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    employees = Employees(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_employees_menu()
    time.sleep(3)

    employees.click_new_employee()
    time.sleep(3)

    assert "/employees/new" in driver.current_url
