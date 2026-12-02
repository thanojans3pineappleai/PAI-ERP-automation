import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Projects import Projects
from Utilities.utilities import USERNAME, PASSWORD, PROJECT_NAME


def test_projects_page_filter_and_search(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    projects = Projects(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_projects_menu()
    time.sleep(3)
    assert projects.is_total_project_displayed()

    projects.click_filter_icon()
    time.sleep(2)
    assert projects.is_active_option_displayed()

    projects.enter_search(PROJECT_NAME)
    time.sleep(3)
    assert PROJECT_NAME.lower() in projects.get_first_project_name().lower()


def test_new_project_popup(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    projects = Projects(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_projects_menu()
    time.sleep(3)

    projects.click_new_project()
    time.sleep(2)
    assert projects.is_popup_heading_displayed()
    assert projects.is_popup_name_displayed()
    assert projects.is_popup_description_displayed()

    projects.click_popup_close()
    time.sleep(2)
    assert projects.is_popup_heading_closed()
