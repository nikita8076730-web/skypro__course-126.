from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service
import time

# Подключаем FirefoxDriver
try:
    from webdriver_manager.firefox import GeckoDriverManager
    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
except ImportError:
    driver = webdriver.Firefox()

try:
    driver.get("http://the-internet.herokuapp.com/login")
    print("Страница загружена")
    time.sleep(1)

    username_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    username_field.send_keys("tomsmith")
    print("Введен username: tomsmith")

    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("SuperSecretPassword!")
    print("Введен password")

    # Кнопка Login - CSS селектор разбит на переменную
    login_selector = "button[type='submit']"
    login_button = driver.find_element(By.CSS_SELECTOR, login_selector)
    login_button.click()
    print("Нажата кнопка Login")

    success_flash = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.flash.success"))
    )

    flash_text = success_flash.text
    print(f"\n✅ Текст зеленой плашки: {flash_text}\n")

    time.sleep(2)

except Exception as e:
    print(f"❌ Ошибка: {e}")

finally:
    time.sleep(1)
    driver.quit()
    print("Браузер закрыт")
