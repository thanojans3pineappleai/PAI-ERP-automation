import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Settings import Settings
from Utilities.utilities import USERNAME, PASSWORD


def test_settings_roles_page(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    settings = Settings(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_settings_menu()
    time.sleep(3)
    assert "settings" in settings.get_heading_text().lower()
    assert settings.is_roles_tab_displayed()

    settings.click_roles_tab()
    time.sleep(2)
    assert settings.is_new_role_input_displayed()
    assert settings.is_add_role_displayed()
    assert settings.get_first_role_id() != ""
