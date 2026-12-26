import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    for route, shot in [
        ("/cart", "screenshots/04_cart_inspect.png"),
        ("/wishlist", "screenshots/05_wishlist_inspect.png"),
    ]:
        url = f"https://medical-equipment-marketplace.netlify.app{route}"
        driver.get(url)
        time.sleep(2)
        driver.save_screenshot(shot)
        print(f"\n=== {route.upper()} ({driver.current_url}) ===")
        print(driver.find_element(By.TAG_NAME, "body").text[:400])
        buttons = [b.text.strip() for b in driver.find_elements(By.TAG_NAME, "button") if b.text.strip()]
        print("Buttons:", buttons)
finally:
    driver.quit()
