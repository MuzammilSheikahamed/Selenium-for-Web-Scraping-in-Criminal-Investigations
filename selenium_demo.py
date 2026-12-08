"""Read a product label from an included local HTML document."""
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By

page = (Path(__file__).resolve().parent / "demo" / "local_page.html").as_uri()
driver = webdriver.Chrome()
try:
    driver.get(page)
    print(driver.find_element(By.ID, "product").text)
    print(driver.find_element(By.ID, "status").text)
finally:
    driver.quit()
