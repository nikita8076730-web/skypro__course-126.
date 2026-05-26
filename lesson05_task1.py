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
    # Если webdriver-manager не установлен
    driver = webdriver.Chrome()

try:
    driver.get("http://uitestingplayground.com/classattr")
    time.sleep(2)

    # XPath разбит на несколько строк для соблюдения длины
    xpath = (
        "//button[contains(concat(' ', normalize-space(@class), ' '), "
        "' btn-primary ')]"
    )
    button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, xpath))
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
        button
    )
    time.sleep(0.5)

    actions = ActionChains(driver)
    actions.move_to_element(button).pause(0.3).perform()
    time.sleep(0.5)

    actions.click_and_hold().pause(0.2).release().perform()
    print("Клик выполнен")

    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert_text = alert.text
    print(f"Alert: '{alert_text}'")
    time.sleep(1.5)
    alert.accept()
    print("Alert закрыт")

    print("\n✅ Скрипт выполнен успешно!")

except Exception as e:
    print(f"❌ Ошибка: {e}")

finally:
    time.sleep(1)
    driver.quit()
