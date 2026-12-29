from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service


def test_links():
    driver = webdriver.Chrome(service=Service("chromedriver.exe"))
    driver.get("https://httpbin.qa-territory.online/links/10")

    links = driver.find_elements(By.TAG_NAME, "a")

    assert len(links) == 9

    for link in links:
        assert link.is_displayed()

    assert "1" in links[0].text

    driver.quit()
