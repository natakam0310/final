from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import allure


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(2)
    yield driver
    driver.quit()


def add_cookie_and_refresh(driver):
    driver.get("https://www.aviasales.ru")  # Открываем страницу, чтобы установить куки
    driver.delete_all_cookies()


@allure.feature("Поиск на сайте Aviasales")
@allure.story("Открытие главной страницы")
def test_open_main_page(driver):
    add_cookie_and_refresh(driver)
    with allure.step("Проверить, что загружена "
    "главная страница Aviasales"):
        assert "Авиабилеты" in driver.page_source


@pytest.mark.ui
@allure.feature("Поиск авиабилетов")
@allure.story("Проверка основного функционала поиска")
def test_valid_search(driver):
    with allure.step("Открываем главную страницу Aviasales"):
        add_cookie_and_refresh(driver)

    with allure.step("Ищем рейс Оренбург → Москва"):
        driver.find_element(By.XPATH, "//input[@placeholder='Откуда']").send_keys("Оренбург")
        driver.find_element(By.XPATH, "//input[@placeholder='Куда']").send_keys("Москва")

    with allure.step("Проверяем, что результаты содержат 'Москва'"):
        assert "Москва" in driver.page_source


@pytest.mark.ui
@allure.feature("Валидация формы")
def test_empty_origin_error_negative(driver):
    with allure.step("Открываем главную страницу Aviasales"):
        add_cookie_and_refresh(driver)

    with allure.step("Пытаемся отправить форму без города вылета"):
        driver.find_element(By.XPATH, "//input[@placeholder='Откуда']").send_keys("")
        driver.find_element(By.XPATH, "//input[@placeholder='Куда']").send_keys("Москва")

    with allure.step("Проверяем сообщение об ошибке"):
        assert "Укажите город вылета" in driver.page_source


@pytest.mark.ui
@allure.feature("Валидация формы")
def test_empty_origin_error(driver):
    with allure.step("Открываем главную страницу Aviasales"):
        add_cookie_and_refresh(driver)

    with allure.step("Пытаемся отправить форму без города прибытия"):
        driver.find_element(By.XPATH, "//input[@placeholder='Откуда']").send_keys("Оренбург")
        driver.find_element(By.XPATH, "//input[@placeholder='Куда']").send_keys("")

    with allure.step("Проверяем сообщение об ошибке"):
        assert "Укажите город прибытия" in driver.page_source


@pytest.mark.ui
@allure.feature("Календарь выбора дат")
def test_date_picker(driver):
    with allure.step("Открываем главную страницу Aviasales"):
        add_cookie_and_refresh(driver)
        driver.find_element(By.XPATH, "//button[contains(@data-test-id,"
        " 'start-date-field')]").click()

    with allure.step("Проверяем видимость календаря"):
        assert driver.find_element(By.XPATH, "//div[contains(@data-test-id,"
        " 'exact-calendar')]").is_displayed()
