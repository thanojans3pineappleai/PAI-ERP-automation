from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException


class Employees:

    def __init__(self, driver):
        self.driver = driver

        self.new_employee_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[1]/div/button/span')
        self.current_tab = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[2]/div[1]/div/button[1]/span')
        self.former_tab = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[2]/div[1]/div/button[2]')
        self.current_heading = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[2]/div[3]/div/div[1]/div[1]/h2')
        self.filter_icon = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[2]/div[3]/div/div[1]/div[2]/div[1]/button/img')
        self.designation_option = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[2]/div[3]/div/div[1]/div[2]/div[1]/div/div[1]/button[1]/span[2]')
        self.search_box = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[2]/div[3]/div/div[1]/div[2]/div[2]/input')
        self.first_emp_id = (By.XPATH, '//*[@id="root"]/div/div[2]/div/section/div[2]/div[3]/div/div[2]/table/tbody/tr[1]/td[1]')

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

    def _type(self, locator, value):
        field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )
        field.clear()
        field.send_keys(value)

    def click_new_employee(self):
        self._click(self.new_employee_button)

    def click_current_tab(self):
        self._click(self.current_tab)

    def click_former_tab(self):
        self._click(self.former_tab)

    def get_current_heading_text(self):
        return self._get_text(self.current_heading)

    def click_filter_icon(self):
        self._click(self.filter_icon)

    def is_designation_option_displayed(self):
        return self._is_displayed(self.designation_option)

    def click_designation_option(self):
        self._click(self.designation_option)

    def enter_search(self, value):
        self._type(self.search_box, value)

    def get_first_emp_id(self):
        return self._get_text(self.first_emp_id)

    def is_first_emp_id_displayed(self):
        return self._is_displayed(self.first_emp_id)
