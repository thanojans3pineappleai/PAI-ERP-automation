from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

        self.username = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[2]/div[1]/input')
        self.password = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[3]/div[1]/input')
        self.login_button = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/button')
        self.logout_button = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[5]')

    def enter_username(self, username):
        self.driver.find_element(*self.username).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    def click_logout(self):
        logout = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.logout_button)
        )
        logout.click()
