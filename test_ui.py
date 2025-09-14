from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import datetime
import pytest
import allure

cookie = {
    "name": "cookie_policy",
    "value": "%7B%22accepted%22%3Atrue%2C%22technical%22%3Atrue%2C%22marketing%22%3Atrue%7D",
    "domain": "www.aviasales.ru",
    "path": "/",
    "secure": True,
    "httpOnly": False,
}

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def add_cookie_and_refresh(driver):
    driver.get("https://www.aviasales.ru")  # Открываем страницу, чтобы установить куки
    driver.delete_all_cookies()
    driver.add_cookie(cookie)
    driver.refresh()  # Обновляем страницу с установленными куки

def select_date(driver, wait, target_date):
    date_str = target_date.strftime("%Y-%m-%d")
    date_cell = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f'td[data-date="{date_str}"]')))
    date_cell.click()

@allure.feature("Поиск на сайте Aviasales")
@allure.story("Открытие главной страницы")
def test_open_main_page(driver):
    add_cookie_and_refresh(driver)
    with allure.step("Проверить, что загружена главная страница Aviasales"):
        assert "Aviasales" in driver.title

@allure.feature("Поиск городов")
@allure.story("Ввод города 'Откуда' - Оренбург")
def test_input_origin_city(driver):
    add_cookie_and_refresh(driver)
    wait = WebDriverWait(driver, 20)
    with allure.step("Ввести город 'Откуда' - Оренбург"):
        origin_input = wait.until(EC.element_to_be_clickable((By.ID, "avia_form_origin-input")))
        origin_input.clear()
        origin_input.send_keys("Оренбург")
        origin_input.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

@allure.feature("Поиск городов")
@allure.story("Ввод города 'Куда' - Москва")
def test_input_destination_city(driver):
    add_cookie_and_refresh(driver)
    wait = WebDriverWait(driver, 20)
    with allure.step("Ввести город 'Куда' - Москва"):
        destination_input = wait.until(EC.element_to_be_clickable((By.ID, "avia_form_destination-input")))
        destination_input.clear()
        destination_input.send_keys("Москва")
        destination_input.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

@allure.feature("Выбор даты")
@allure.story("Выбор даты вылета")
def test_select_depart_date(driver):
    add_cookie_and_refresh(driver)
    wait = WebDriverWait(driver, 20)
    with allure.step("Выбрать дату вылета"):
        depart_date_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-test-id="start-date-field"]')))
        depart_date_btn.click()
        select_date(driver, wait, datetime.datetime(2025, 9, 15))

@allure.feature("Выбор даты")
@allure.story("Выбор даты прилета")
def test_select_return_date(driver):
    add_cookie_and_refresh(driver)
    wait = WebDriverWait(driver, 20)
    with allure.step("Выбрать дату прилета"):
        return_date_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-test-id="end-date-value"]')))
        return_date_btn.click()
        select_date(driver, wait, datetime.datetime(2025, 9, 25))

@allure.feature("Поиск билетов")
@allure.story("Нажать кнопку 'Найти билеты'")
def test_click_search_button(driver):
    add_cookie_and_refresh(driver)
    wait = WebDriverWait(driver, 20)
    with allure.step("Нажать кнопку 'Найти билеты'"):
        search_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[(text(),'Найти билеты')]")))
        search_button.click()
        wait.until(EC.url_contains("search"))

