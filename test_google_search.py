from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


def test_google_search_positive(browser_settings):
    browser_settings.get("https://www.google.com")
    # Находим поле поиска
    search_input = browser_settings.find_element(By.NAME, "q")
    search_input.send_keys("selene")
    search_input.send_keys(Keys.ENTER)

    # Проверяем, что в результатах есть искомый текст
    assert "selene" in browser_settings.page_source


def test_google_search_negative(browser_settings):
    browser_settings.get("https://www.google.com")

    # Вводим случайный набор символов (Задание №5)
    random_text = "asdfghjkl1234567890qwertyuiop"
    search_input = browser_settings.find_element(By.NAME, "q")
    search_input.send_keys(random_text)
    search_input.send_keys(Keys.ENTER)

    # Проверяем наличие сообщения о том, что ничего не найдено
    result_text = browser_settings.find_element(By.ID, "res").text
    assert f"По запросу {random_text} ничего не найдено" in result_text