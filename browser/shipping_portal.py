from selenium import webdriver
import time

def open_shipping_portal():

    driver = webdriver.Chrome()
    driver.get("https://example.com")

    time.sleep(3)
    print("Shipping portal opened.")

    driver.quit()