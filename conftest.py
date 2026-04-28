import os
import pytest
from selenium import webdriver


SCREENSHOTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    options.add_argument("--disable-features=PasswordLeakDetection,AutofillServerCommunication,PasswordManagerOnboarding")
    options.add_argument("--disable-save-password-bubble")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "autofill.profile_enabled": False,
        "autofill.credit_card_enabled": False,
    })
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(5)

    yield drv

    drv.quit()


@pytest.fixture
def screenshots_dir():
    return SCREENSHOTS_DIR