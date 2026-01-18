import pytest
from selenium import webdriver

@pytest.fixture
def browser_settings():
    driver = webdriver.Chrome()
    # Устанавливаем размер окна (Задание №4)
    driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()