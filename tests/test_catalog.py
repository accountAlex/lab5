import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"


def _login(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))


def test_b1_catalog_loaded(driver):
    _login(driver)
    items = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(items) == 6, f"Ожидалось 6 товаров, получено {len(items)}"


def test_b2_scroll_to_last_product(driver, screenshots_dir):
    _login(driver)

    items = driver.find_elements(By.CLASS_NAME, "inventory_item")
    last_item = items[-1]

    driver.execute_script(
        "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
        last_item
    )
    time.sleep(1)  # для устойчивости визуальной фиксации

    # Скриншот после скролла
    driver.save_screenshot(os.path.join(screenshots_dir, "02_catalog_scrolled.png"))

    # Проверка, что элемент находится в зоне видимости
    assert last_item.is_displayed()


def test_b3_sort_by_price_low_to_high(driver):
    _login(driver)

    sort = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort.select_by_value("lohi")

    prices = [
        float(el.text.replace("$", ""))
        for el in driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    ]
    assert prices == sorted(prices), \
        f"Цены не отсортированы по возрастанию: {prices}"


def test_b4_catalog_screenshot(driver, screenshots_dir):
    _login(driver)
    path = os.path.join(screenshots_dir, "03_catalog_main.png")
    driver.save_screenshot(path)
    assert os.path.exists(path), "Скриншот не был сохранён"
