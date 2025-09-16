
📌 Описание задачи
Проект автоматизирует тестирование сайта Ависейлс с помощью UI и API тестов.
Для работы на сейте не требуется авторизация, но требуется работа с Cookies
ПУТЬ:
DevTools
Application
Cookies
В фильтре написать cookies_policy - выбрать в графе value актуальньне значение
В рамках проекта реализованы:
UI тесты поиска рейсов по заданному маршруту, ищем рейс без указания города вылета или города прибытия .
API тесты работы с главной страницой:поиск на латинице или кириллице гороа вылета(прибытия),поиск по фикированной дате.
Использование Page Object для UI тестов.
Генерация Allure-отчётов для наглядной аналитики.
📂 Структура проекта
final/ │ test_api.py test_ui requirements.txt # Зависимости проекта └── README.md # Описание проекта
⚙️ Подготовка окружения
Клонировать проект:
git clone <ссылка-на-репозиторий>
cd project

Создать виртуальное окружение и активировать его:
python -m venv venv
source venv/bin/activate       # macOS / Linux
venv\Scripts\activate          # Windows

Установить зависимости:
pip install -r requirements.txt

🚀 Запуск тестов

UI тесты:
pytest test_ui.py --alluredir=allure-results

API тесты:
pytest test_api.py --alluredir=allure-results

Все тесты:
pytest --alluredir=allure-results



📊 Просмотр Allure отчёта

Сформировать результаты:
pytest --alluredir=allure-results

Запустить сервер Allure:
allure serve allure-results


📝 Примечания

UI тесты используют WebDriverWait вместо time.sleep() для стабильности.

API тесты используют библиотеку requests.

Проект поддерживает повторяемость тестов — можно запускать 10+ раз подряд без изменения кода.