import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"


def _login_and_add_item(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()


def _fill_field(driver, by, locator, value):
    field = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((by, locator))
    )
    field.clear()
    field.send_keys(value)
    actual = field.get_attribute("value")
    assert actual == value, \
        f"Не удалось ввести '{value}' в поле {locator}: фактически '{actual}'"
    return field


def _click_when_ready(driver, by, locator):
    btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((by, locator))
    )
    btn.click()
    return btn


def test_d1_fill_checkout_form(driver):
    _login_and_add_item(driver)
    _click_when_ready(driver, By.CLASS_NAME, "shopping_cart_link")
    _click_when_ready(driver, By.ID, "checkout")

    # Заполнение трёх обязательных полей формы с верификацией
    _fill_field(driver, By.ID, "first-name", "Ivan")
    _fill_field(driver, By.ID, "last-name", "Petrov")
    _fill_field(driver, By.ID, "postal-code", "12345")

    _click_when_ready(driver, By.ID, "continue")

    WebDriverWait(driver, 15).until(EC.url_contains("checkout-step-two.html"))
    assert "checkout-step-two.html" in driver.current_url


def test_d2_complete_purchase(driver, screenshots_dir):
    _login_and_add_item(driver)
    _click_when_ready(driver, By.CLASS_NAME, "shopping_cart_link")
    _click_when_ready(driver, By.ID, "checkout")

    # Заполнение формы с верификацией
    _fill_field(driver, By.ID, "first-name", "Ivan")
    _fill_field(driver, By.ID, "last-name", "Petrov")
    _fill_field(driver, By.ID, "postal-code", "12345")
    _click_when_ready(driver, By.ID, "continue")

    WebDriverWait(driver, 15).until(EC.url_contains("checkout-step-two.html"))

    finish_btn = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "finish"))
    )
    driver.execute_script(
        "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
        finish_btn
    )
    time.sleep(1)

    driver.save_screenshot(os.path.join(screenshots_dir, "05_checkout_overview.png"))

    driver.execute_script("arguments[0].click();", finish_btn)
    WebDriverWait(driver, 15).until(EC.url_contains("checkout-complete.html"))

    header = driver.find_element(By.CLASS_NAME, "complete-header")
    assert "Thank you for your order" in header.text

    driver.save_screenshot(os.path.join(screenshots_dir, "06_purchase_complete.png"))


def test_d3_empty_form_validation(driver):
    _login_and_add_item(driver)
    _click_when_ready(driver, By.CLASS_NAME, "shopping_cart_link")
    _click_when_ready(driver, By.ID, "checkout")
    _click_when_ready(driver, By.ID, "continue")

    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert "First Name is required" in error.text
