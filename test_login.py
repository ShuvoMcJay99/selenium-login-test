# test_login.py (top of file)
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    # force webdriver-manager to download a fresh proper chromedriver exe
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    yield driver
    driver.quit()

def test_google_search(driver):
    driver.get("https://www.google.com")
    # a tiny, safe test — keep it short for portfolio demo
    assert "Google" in driver.title
