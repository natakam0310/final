import requests
import allure
import pytest

BASE_URL = "https://www.aviasales.ru"
"""Набор тестов для Авиасейлс API."""


@allure.title("Поиск города на латинице - позитивный тест")
@pytest.mark.api
def test_search_tickets_status_code():
    """Поиск города на латинице например Moscow"""
    response = requests.get(f"{BASE_URL}/search",
    params={"from": 'Moscow', "to": "Istanbul"})
    assert response.status_code == 200


@allure.title("Поиск города на кириллице - позитивный тест")
def test_search_city_get():
   """Поиск города на кириллице например Оренбург"""
   response = requests.get(f"{BASE_URL}/search",
    params={"from": 'Оренбург', "to": "Istanbul"})
   assert response.status_code == 200


@allure.title("Дата отправления например - 19.09.2025 - позитивный тест")
def test_search_specific_date_get():
    """Дата отправления фиксированная 19.09.2025"""
    response = requests.get(f"{BASE_URL}/search",
    params={"depart_date": '2025-09-19',
    "from": 'Оренбург', "to": "Istanbul"})
    assert response.status_code == 200


@allure.title("Пустое поле в графе город прибытия - негативный тест")
def test_search_tickets_negative():
    """Пустое поле в графе город прибытия"""
    response = requests.get(f"{BASE_URL}/search",
    params={"from": '', "to": "Istanbul"})
    assert response.status_code == 200


@allure.title("Поиск билетов без указания даты - негативный тест")
def test_search_without_date_get():
    """Поиск билетов без указания даты"""
    response = requests.get(f"{BASE_URL}/search",
    params={"depart_date": '', "from": 'Sochi', "to": "Istanbul"})
    assert response.status_code == 200
