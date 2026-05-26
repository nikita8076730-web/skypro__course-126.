from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
import time

# Подключаем ChromeDriver
try:
    from webdriver_manager.chrome import ChromeDriverManager
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
except ImportError:
    driver = webdriver.Chrome()

try:
    driver.get("http://uitestingplayground.com/dynamicid")
    print("Страница загружена")
    time.sleep(1)

    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".btn.btn-primary"))
    )

    print(f"Кнопка найдена. Классы: {button.get_attribute('class')}")

    driver.execute_script(
        "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
        button
    )
    time.sleep(0.5)

    actions = ActionChains(driver)
    actions.move_to_element(button).pause(0.3).click().perform()

    print("Клик по кнопке выполнен")
    time.sleep(1.5)

    print("✅ Скрипт выполнен успешно")

except Exception as e:
    print(f"❌ Ошибка: {e}")

finally:
    time.sleep(1)
    driver.quit()
