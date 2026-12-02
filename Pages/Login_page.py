from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

        self.username = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[2]/div[1]/input')
        self.password = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[3]/div[1]/input')
        self.login_button = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/button')
        self.logout_button = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[7]')

    def enter_username(self, username):
        self.driver.find_element(*self.username).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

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

    def click_logout(self):
        self._click(self.logout_button)
