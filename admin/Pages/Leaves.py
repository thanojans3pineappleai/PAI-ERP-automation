from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException


class Leaves:

    def __init__(self, driver):
        self.driver = driver

        self.all_leaves_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[2]/div[1]')
        self.pending_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[2]/div[2]')
        self.approved_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[2]/div[3]')
        self.rejected_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[2]/div[4]')
        self.heading = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[3]/div[1]/h3')
        self.filter_icon = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[3]/div[1]/div/div[1]/button/img')
        self.full_day_option = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[3]/div[1]/div/div[1]/div/div[1]/button[1]/span[1]')
        self.clear_all_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[3]/div[1]/div/div[1]/div/button')
        self.search_box = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[3]/div[1]/div/div[2]/input')
        self.first_employee_name = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[3]/div[3]/div[1]/table/tbody/tr[1]/td[1]')
        self.first_view_icon = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/div[3]/div[3]/div[1]/table/tbody/tr[1]/td[7]/div/button/img')
        self.balance_popup = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[3]/div/div/div[1]/div[2]/div/div[1]')
        self.popup_close = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[3]/div/div/button/img')

    def _click(self, locator):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        try:
            element.click()
        except WebDriverException:
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", element)

    def _get_text(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        ).text

    def _is_displayed(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def _is_closed(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def _type(self, locator, value):
        field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )
        field.clear()
        field.send_keys(value)

    def is_all_leaves_displayed(self):
        return self._is_displayed(self.all_leaves_card)

    def is_pending_displayed(self):
        return self._is_displayed(self.pending_card)

    def is_approved_displayed(self):
        return self._is_displayed(self.approved_card)

    def is_rejected_displayed(self):
        return self._is_displayed(self.rejected_card)

    def get_heading_text(self):
        return self._get_text(self.heading)

    def click_filter_icon(self):
        self._click(self.filter_icon)

    def is_full_day_option_displayed(self):
        return self._is_displayed(self.full_day_option)

    def click_full_day_option(self):
        self._click(self.full_day_option)

    def is_clear_all_displayed(self):
        return self._is_displayed(self.clear_all_button)

    def click_clear_all(self):
        self._click(self.clear_all_button)

    def enter_search(self, value):
        self._type(self.search_box, value)

    def get_first_employee_name(self):
        return self._get_text(self.first_employee_name)

    def click_first_view_icon(self):
        self._click(self.first_view_icon)

    def is_balance_popup_displayed(self):
        return self._is_displayed(self.balance_popup)

    def is_balance_popup_closed(self):
        return self._is_closed(self.balance_popup)

    def click_popup_close(self):
        self._click(self.popup_close)
