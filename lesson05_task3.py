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
    # Если webdriver-manager не установлен
    driver = webdriver.Firefox()

try:
    driver.get("http://the-internet.herokuapp.com/inputs")
    print("Страница загружена")
    time.sleep(1)

    input_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "input"))
    )

    input_type = input_field.get_attribute("type")
    print(f"Найдено поле ввода, тип: {input_type}")

    input_field.send_keys("12345")
    print("Введено: 12345")
    time.sleep(1)

    current_value = input_field.get_attribute("value")
    print(f"Текущее значение поля: {current_value}")

    input_field.clear()
    print("Поле очищено")
    time.sleep(1)

    cleared_value = input_field.get_attribute("value")
    print(f"Значение после очистки: '{cleared_value}'")

    input_field.send_keys("54321")
    print("Введено: 54321")
    time.sleep(1)

    final_value = input_field.get_attribute("value")
    print(f"Итоговое значение поля: {final_value}")

    print("\n✅ Скрипт выполнен успешно!")

except Exception as e:
    print(f"❌ Ошибка: {e}")

finally:
    time.sleep(1.5)
    driver.quit()
    print("Браузер закрыт")
