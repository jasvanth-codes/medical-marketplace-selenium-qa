import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN_URL = "https://medical-equipment-marketplace.netlify.app/login"

EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
INVALID_ERROR = (By.XPATH, "//*[contains(text(), 'Invalid Email or Password')]")

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get(LOGIN_URL)
    WebDriverWait(browser, 15).until(EC.visibility_of_element_located(EMAIL_INPUT))
    yield browser
    browser.quit()

def test_tc01_empty_email_and_password(driver):
    driver.find_element(*LOGIN_BUTTON).click()
    assert "/login" in driver.current_url
    msg = driver.find_element(*EMAIL_INPUT).get_attribute("validationMessage")
    assert msg != "", "Expected HTML5 validation message on empty email"
    driver.save_screenshot("screenshots/pytest_tc01.png")

def test_tc02_empty_password(driver):
    driver.find_element(*EMAIL_INPUT).send_keys("qa_test@example.com")
    driver.find_element(*LOGIN_BUTTON).click()
    assert "/login" in driver.current_url
    msg = driver.find_element(*PASSWORD_INPUT).get_attribute("validationMessage")
    assert msg != "", "Expected HTML5 validation message on empty password"
    driver.save_screenshot("screenshots/pytest_tc02.png")

def test_tc03_empty_email(driver):
    driver.find_element(*PASSWORD_INPUT).send_keys("SomePass@123")
    driver.find_element(*LOGIN_BUTTON).click()
    assert "/login" in driver.current_url
    msg = driver.find_element(*EMAIL_INPUT).get_attribute("validationMessage")
    assert msg != "", "Expected HTML5 validation message on empty email"
    driver.save_screenshot("screenshots/pytest_tc03.png")

def test_tc04_invalid_credentials(driver):
    driver.find_element(*EMAIL_INPUT).send_keys("wronguser@example.com")
    driver.find_element(*PASSWORD_INPUT).send_keys("WrongPass@123")
    driver.find_element(*LOGIN_BUTTON).click()
    try:
        error_el = WebDriverWait(driver, 30).until(
            EC.visibility_of_element_located(INVALID_ERROR)
        )
    except Exception:
        driver.save_screenshot("screenshots/pytest_tc04_failure.png")
        raise
    assert "/login" in driver.current_url
    assert "Invalid Email or Password" in error_el.text
    driver.save_screenshot("screenshots/pytest_tc04.png")
