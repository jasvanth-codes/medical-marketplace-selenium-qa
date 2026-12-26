import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN_URL = "https://medical-equipment-marketplace.netlify.app/login"

EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
INVALID_ERROR = (By.XPATH, "//*[contains(text(), 'Invalid Email or Password')]")

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

def open_login():
    driver.get(LOGIN_URL)
    wait.until(EC.visibility_of_element_located(EMAIL_INPUT))

try:
    # TC01: Empty Email and Empty Password
    open_login()
    driver.find_element(*LOGIN_BUTTON).click()
    time.sleep(1)
    assert "/login" in driver.current_url, "TC01 Failed: Left login page!"
    email_msg = driver.find_element(*EMAIL_INPUT).get_attribute("validationMessage")
    assert email_msg != "", "TC01 Failed: No validation message on empty email!"
    driver.save_screenshot("screenshots/tc01_empty_both.png")
    print(f"[PASS] TC01 | Email validation: '{email_msg}'")

    # TC02: Empty Password (email entered)
    open_login()
    driver.find_element(*EMAIL_INPUT).send_keys("qa_test@example.com")
    driver.find_element(*LOGIN_BUTTON).click()
    time.sleep(1)
    assert "/login" in driver.current_url, "TC02 Failed: Left login page!"
    pwd_msg = driver.find_element(*PASSWORD_INPUT).get_attribute("validationMessage")
    assert pwd_msg != "", "TC02 Failed: No validation message on empty password!"
    driver.save_screenshot("screenshots/tc02_empty_password.png")
    print(f"[PASS] TC02 | Password validation: '{pwd_msg}'")

    # TC03: Empty Email (password entered)
    open_login()
    driver.find_element(*PASSWORD_INPUT).send_keys("SomePass@123")
    driver.find_element(*LOGIN_BUTTON).click()
    time.sleep(1)
    assert "/login" in driver.current_url, "TC03 Failed: Left login page!"
    email_msg = driver.find_element(*EMAIL_INPUT).get_attribute("validationMessage")
    assert email_msg != "", "TC03 Failed: No validation message on empty email!"
    driver.save_screenshot("screenshots/tc03_empty_email.png")
    print(f"[PASS] TC03 | Email validation: '{email_msg}'")

    # TC04: Invalid Credentials - wait explicitly for the real error banner
    open_login()
    driver.find_element(*EMAIL_INPUT).send_keys("wronguser@example.com")
    driver.find_element(*PASSWORD_INPUT).send_keys("WrongPass@123")
    driver.find_element(*LOGIN_BUTTON).click()
    error_el = wait.until(EC.visibility_of_element_located(INVALID_ERROR))
    assert "/login" in driver.current_url, "TC04 Failed: Unexpected redirect!"
    assert "Invalid Email or Password" in error_el.text, f"TC04 Failed: Unexpected text '{error_el.text}'"
    driver.save_screenshot("screenshots/tc04_invalid_creds.png")
    print(f"[PASS] TC04 | Verified error message: '{error_el.text.strip()}'")

finally:
    print("\nClosing browser...")
    driver.quit()
