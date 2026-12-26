import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://medical-equipment-marketplace.netlify.app/"

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(URL)
    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(2)

    print("Page URL:", driver.current_url)
    driver.save_screenshot("screenshots/03_products_inspect.png")

    print("\n--- INPUTS (Search / Filter) ---")
    for i, inp in enumerate(driver.find_elements(By.TAG_NAME, "input"), start=1):
        print(
            f"{i}. type='{inp.get_attribute('type')}' | "
            f"id='{inp.get_attribute('id')}' | "
            f"name='{inp.get_attribute('name')}' | "
            f"placeholder='{inp.get_attribute('placeholder')}'"
        )

    print("\n--- SELECT DROPDOWNS ---")
    for i, sel in enumerate(driver.find_elements(By.TAG_NAME, "select"), start=1):
        print(f"{i}. id='{sel.get_attribute('id')}' | name='{sel.get_attribute('name')}' | options='{sel.text.replace(chr(10), ', ')}'")

    print("\n--- NAVIGATION LINKS ---")
    for i, a in enumerate(driver.find_elements(By.TAG_NAME, "a"), start=1):
        text = a.text.strip()
        href = a.get_attribute("href")
        if text:
            print(f"{i}. text='{text}' | href='{href}'")

finally:
    driver.quit()
