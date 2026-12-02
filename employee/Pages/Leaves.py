import time
import random
from datetime import date, timedelta

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class Leaves:

    def __init__(self, driver):
        self.driver = driver

        self.apply_leave_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[1]/div/button')
        self.popup_title = (By.XPATH, '//*[@id="mp-title"]')
        self.leave_type_dropdown = (By.XPATH, '//*[@id="mp-leave-select"]/span')

        self.submit_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[2]/button')

        self.form_submit_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[6]/button')

        self.option_full_day = (By.XPATH, "//*[normalize-space(.)='Full Day']")
        self.option_half_day = (By.XPATH, "//*[normalize-space(.)='Half Day']")
        self.option_hours_permission = (By.XPATH, "//*[normalize-space(.)='Hours Permission']")

        self.option_full_day_click = (By.XPATH, "//*[normalize-space(text())='Full Day']")

        self.start_date_input = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[2]/div[1]/div[1]/input[1]')
        self.end_date_input = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[2]/div[2]/div[1]/input[1]')

        self.reason_locators = [
            (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[3]/div/div/div[1]'),
            (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[3]/div/input'),
            (By.XPATH, "//form//*[normalize-space(text())='Reason']/following::input[1]"),
            (By.XPATH, "//form//input[@value='Sick']"),
        ]

        self.reason_option_locators = [
            (By.XPATH, "(//*[@role='option'])[1]"),
            (By.XPATH, "//form/div[3]//ul/li[1]"),
            (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[3]/div[1]/div/div[2]'),
        ]

        self.success_text = (By.XPATH, "//*[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'success')]")

        self.calendar_select = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[2]/div[1]/div[2]/div[1]/div[2]/div[1]/div[1]/select[1]')

    def click_apply_leave(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.apply_leave_button)
        )
        button.click()

    def is_leave_popup_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.popup_title)
            )
            return True
        except TimeoutException:
            return False

    def click_leave_type_dropdown(self):
        dropdown = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.leave_type_dropdown)
        )
        dropdown.click()

    def _is_displayed(self, locator):
        try:
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_full_day_displayed(self):
        return self._is_displayed(self.option_full_day)

    def is_half_day_displayed(self):
        return self._is_displayed(self.option_half_day)

    def is_hours_permission_displayed(self):
        return self._is_displayed(self.option_hours_permission)

    def click_submit(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.submit_button)
        )
        self.driver.execute_script("arguments[0].click();", button)

    def select_full_day(self):
        option = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.option_full_day_click)
        )
        option.click()

    def open_full_form(self):
        self.select_full_day()
        time.sleep(2)
        self.click_submit()
        time.sleep(2)

    def _type_date(self, locator, value):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        self.driver.execute_script("arguments[0].focus();", element)
        element.send_keys(value)
        element.send_keys(Keys.TAB)

    def enter_start_date(self, value):
        self._type_date(self.start_date_input, value)

    def enter_end_date(self, value):
        self._type_date(self.end_date_input, value)

    def _find_first(self, locators, wait_seconds=4):
        for locator in locators:
            try:
                return WebDriverWait(self.driver, wait_seconds).until(
                    EC.presence_of_element_located(locator)
                )
            except TimeoutException:
                continue
        return None

    def select_reason(self):
        dropdown = self._find_first(self.reason_locators)
        if dropdown is None:
            forms = self.driver.find_elements(By.XPATH, "//form")
            html = forms[0].get_attribute("outerHTML")[:4000] if forms else "no form found"
            raise TimeoutException("Reason field not found. Form HTML: " + html)

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", dropdown
        )
        self.driver.execute_script("arguments[0].click();", dropdown)
        time.sleep(1)

        option = self._find_first(self.reason_option_locators, wait_seconds=3)
        if option is not None:
            self.driver.execute_script("arguments[0].click();", option)
            time.sleep(1)

    def click_form_submit(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.form_submit_button)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", button
        )
        self.driver.execute_script("arguments[0].click();", button)

    def is_leave_submitted(self):
        return self._is_displayed(self.success_text)

    @staticmethod
    def _random_weekday(start_offset, end_offset):
        while True:
            day = date.today() + timedelta(days=random.randint(start_offset, end_offset))
            if day.weekday() < 5:
                return day.strftime("%m/%d/%Y")

    @staticmethod
    def get_future_weekday():
        return Leaves._random_weekday(30, 90)

    @staticmethod
    def get_past_weekday():
        return Leaves._random_weekday(-60, -7)

    def get_calendar_value(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.calendar_select)
        )
        return Select(element).first_selected_option.text.strip()

    def go_to_next_calendar_month(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.calendar_select)
        )
        select = Select(element)
        current_index = select.options.index(select.first_selected_option)
        next_index = current_index + 1 if current_index + 1 < len(select.options) else 0
        select.select_by_index(next_index)
