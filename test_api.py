import requests
import allure

BASE_URL = "https://www.aviasales.ru" 
"""Набор тестов для Авиасейлс API."""

@allure.title("Поиск города на кириллице - позитивный тест")
def test_search_city_get():
   """Поиск города на кириллице например Оренбург"""
   params = {
    "locale": "ru_RU",
    "max": 7,
    "term": "Оренбург",
    "types[]": "city",
    "types[]": "airport"
}
   response = requests.get(BASE_URL, params=params)
   assert response.status_code == 200


@allure.title("Поиск города на латинице - позитивный тест")
def test_search_city_latin_get():
    """Поиск города на латинице например Moscow"""
    params = {
    "locale": "ru",
    "max": 7,
    "term": "Moscow",
    "types[]": ["city", "airport"]
}
    response = requests.get(BASE_URL, params=params)
    assert response.status_code == 200
    
@allure.title("Дата отправления например - 19.09.2025 - позитивный тест")

def test_search_specific_date_get():
    """Дата отправления фиксированная 19.09.2025"""
    params = {
        "brand": "AS",
        "currency": "rub",
        "depart_date": "2025-09-19",  # фиксированная дата отправления
        "destination_iata": "REN",
        "locale": "ru",
        "RU": "1",
        "one_way": "false",
        "origin_iata": "MOW"
    }
    response = requests.get(BASE_URL, params=params)
    assert response.status_code == 200

@allure.title("Пустое поле в графе город прибытия - негативный тест")
def test_search_empty_arrival_city_get():
    """Пустое поле в графе город прибытия"""
    params = {"departure_city": "Оренбург", "arrival_city": "", "departure_date": "2025-09-19"}
    response = requests.get(BASE_URL, params=params)
    assert response.status_code == 200

@allure.title ("Поиск билетов без указания даты - негативный тест")
def test_search_without_date_get():
    """Поиск билетов без указания даты"""
    params = {"departure_city": "Moscow", "arrival_city": "Sochi"}
    response = requests.get(BASE_URL, params=params)
    assert response.status_code == 200
