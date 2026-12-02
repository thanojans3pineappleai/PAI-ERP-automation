from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class MyTasks:

    def __init__(self, driver):
        self.driver = driver

        self.task_open_icon = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[2]/div[5]/div[2]/div[1]/div[1]/img')
        self.popup_status = (By.XPATH, "//*[normalize-space(text())='Status']/following::*[1]")
        self.priority_group = (By.XPATH, "//*[normalize-space(text())='Priority']/following::*[1]")
        self.priority_high = (By.XPATH, "//*[normalize-space(text())='High']")
        self.priority_medium = (By.XPATH, "//*[normalize-space(text())='Medium']")

        self.leave_task_icon = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[2]/div[1]/div[2]/div/div[1]/img')
        self.move_button = (By.XPATH, "//*[normalize-space(text())='Move to In Progress']")

    def click_task_open_icon(self):
        icon = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.task_open_icon)
        )
        icon.click()

    def get_popup_status(self):
        status = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.popup_status)
        )
        return status.text

    def get_priority_html(self):
        group = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.priority_group)
        )
        return group.get_attribute("outerHTML")

    def click_priority_high(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.priority_high)
        )
        self.driver.execute_script("arguments[0].click();", button)

    def click_priority_medium(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.priority_medium)
        )
        self.driver.execute_script("arguments[0].click();", button)

    def click_leave_task_icon(self):
        icon = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.leave_task_icon)
        )
        icon.click()

    def click_move_button(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.move_button)
        )
        button.click()

    def get_move_button_text(self):
        try:
            button = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.move_button)
            )
            return button.text
        except TimeoutException:
            return ""
