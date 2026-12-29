from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_navigation():
    driver = webdriver.Chrome(service=Service("chromedriver.exe"))
    driver.get("https://httpbin.qa-territory.online")

    link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.LINK_TEXT, "HTML Form"))
    )
    link.click()

    assert "/forms/post" in driver.current_url

    driver.back()
    expected_url = "https://httpbin.qa-territory.online"
    assert driver.current_url.rstrip("/") == expected_url

    driver.quit()
