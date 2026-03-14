import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2
    })

    options.add_argument("--incognito")

    driver = webdriver.Chrome(options=options)
    driver.get("https://www.saucedemo.com")
    driver.maximize_window()

    yield driver

    driver.quit()
