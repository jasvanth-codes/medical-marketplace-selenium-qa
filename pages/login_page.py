from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    URL = "https://medical-equipment-marketplace.netlify.app/login"

    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    INVALID_ERROR = (By.XPATH, "//*[contains(text(), 'Invalid Email or Password')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def load(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))

    def enter_email(self, email):
        field = self.driver.find_element(*self.EMAIL_INPUT)
        field.clear()
        field.send_keys(email)

    def enter_password(self, password):
        field = self.driver.find_element(*self.PASSWORD_INPUT)
        field.clear()
        field.send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_email_validation(self):
        return self.driver.find_element(*self.EMAIL_INPUT).get_attribute("validationMessage")

    def get_password_validation(self):
        return self.driver.find_element(*self.PASSWORD_INPUT).get_attribute("validationMessage")

    def wait_for_invalid_error(self, timeout=30):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(self.INVALID_ERROR)
        ).text
