from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException


class Settings:

    def __init__(self, driver):
        self.driver = driver

        self.heading = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div')
        self.roles_tab = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button')
        self.new_role_input = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[3]/div/div/div[1]/div[2]/input')
        self.add_role_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[3]/div/div/div[1]/div[2]/button')
        self.first_role_id = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[3]/div/div/div[2]/div[2]/table/tbody/tr[1]/td[1]')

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

    def get_heading_text(self):
        return self._get_text(self.heading)

    def is_roles_tab_displayed(self):
        return self._is_displayed(self.roles_tab)

    def click_roles_tab(self):
        self._click(self.roles_tab)

    def is_new_role_input_displayed(self):
        return self._is_displayed(self.new_role_input)

    def is_add_role_displayed(self):
        return self._is_displayed(self.add_role_button)

    def get_first_role_id(self):
        return self._get_text(self.first_role_id)
