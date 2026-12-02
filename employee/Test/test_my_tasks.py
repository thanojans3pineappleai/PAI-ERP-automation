import time
import pytest
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.MyTasks import MyTasks


def test_task_overview_popup(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    my_tasks = MyTasks(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_my_tasks()
    time.sleep(3)

    before = driver.page_source

    my_tasks.click_task_open_icon()
    time.sleep(3)

    assert driver.page_source != before


def test_task_status_matches_column(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    my_tasks = MyTasks(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_my_tasks()
    time.sleep(3)

    my_tasks.click_task_open_icon()
    time.sleep(3)

    assert "Completed" in my_tasks.get_popup_status()


def test_task_priority_cannot_be_changed(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    my_tasks = MyTasks(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_my_tasks()
    time.sleep(3)

    my_tasks.click_task_open_icon()
    time.sleep(3)

    before = my_tasks.get_priority_html()

    my_tasks.click_priority_high()
    time.sleep(1)
    my_tasks.click_priority_medium()
    time.sleep(1)

    assert my_tasks.get_priority_html() == before


def test_move_task_to_in_progress(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    my_tasks = MyTasks(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_my_tasks()
    time.sleep(3)

    if not driver.find_elements(*my_tasks.leave_task_icon):
        pytest.skip("Task is no longer in To Do")

    my_tasks.click_leave_task_icon()
    time.sleep(3)

    assert "To Do" in my_tasks.get_popup_status()

    before = my_tasks.get_move_button_text()

    my_tasks.click_move_button()
    time.sleep(3)

    assert my_tasks.get_move_button_text() != before
