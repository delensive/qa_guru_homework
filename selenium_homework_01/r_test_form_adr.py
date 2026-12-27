import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# Первый шаг - выделение каждого теста в отдельную функцию и ее последующий вызов


def test():
    print("Рефакторинг - итерация!")

    # 1. Запуск браузера Chrome
    driver = webdriver.Chrome()

    try:
        # 2. Открытие страницы
        driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
        driver.maximize_window()
        time.sleep(5)  # Пауза, чтобы визуально заметить открытие

        # 3. Поиск элементов и заполнение полей
        address1 = driver.find_element(By.ID, "currentAddress")

        address1.send_keys("г.Тихвин, ул.Связи, д.47")

        # Находим поле Email по его ID и вводим текст
        address2 = driver.find_element(By.ID, "permanentAddress")
        address2.send_keys("г.Санкт-Петербург, Ленинградский вокзал")

        # Находим кнопку Submit по ее ID и кликаем
        submit_button = driver.find_element(By.ID, "submit")
        submit_button.click()

        # 4. Проверка результата
        time.sleep(5)  # Пауза, чтобы увидеть результат отправки

        # Находим блок с отправленными данными
        result_box = driver.find_element(By.ID, "output")

        # Проверяем, что в блоке результата появился введенный текст
        assert "г.Тихвин, ул.Связи, д.47" in result_box.text
        assert "г.Санкт-Петербург, Ленинградский вокзал" in result_box.text
        print("Тест успешно пройден!")

    finally:
        # 5. Закрытие браузера в любом случае
        driver.quit()


test()
