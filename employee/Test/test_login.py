import time
from Pages.Login_page import LoginPage


def test_login(driver):
    login_page = LoginPage(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    time.sleep(1)

    login_page.enter_password("Humaiz#1234")
    time.sleep(1)

    login_page.click_login()
    time.sleep(5)

    assert "employee-dashboard" in driver.current_url

    login_page.click_logout()
    time.sleep(3)
