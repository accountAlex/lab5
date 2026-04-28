# Автоматизированное дымовое тестирование веб-сервиса SauceDemo

Лабораторная работа № 5 — автоматизация функционального тестирования
веб-сервиса методом дымового тестирования.

## 1. Объект тестирования

**SauceDemo** — https://www.saucedemo.com  
тут небольшой комментарий, я не совсем понял, нужно ли было использовать свой какой-то проект, но так как мои проекты, где есть авторизация не выложены на хостинг, то я нашел на просторах интернета данный сайт, который служит как раз для обучения тестированию на основе интернет магазина

## 2. Стек технологий

| Компонент | Версия | Назначение |
|-----------|--------|------------|
| Python | 3.10+ | Язык реализации тестов |
| Selenium WebDriver | 4.20 | Драйвер автоматизации браузера |
| pytest | 8.2 | Тест-раннер и система ассертов |
| webdriver-manager | 4.0 | Автозагрузка ChromeDriver |
| Google Chrome | актуальная | Тестовый браузер |

## 3. Структура проекта

```
auto-tests/
├── README.md              — настоящий файл
├── checklist.md           — чек-лист дымовых тестов
├── REPORT.md              — отчёт о выполнении тестирования
├── requirements.txt       — Python-зависимости
├── pytest.ini             — конфигурация pytest
├── conftest.py            — общая фикстура драйвера
├── .gitignore             — исключения для Git
├── tests/
│   ├── test_login.py      — авторизация (3 теста)
│   ├── test_catalog.py    — каталог и сортировка (4 теста)
│   ├── test_cart.py       — работа с корзиной (4 теста)
│   └── test_checkout.py   — оформление заказа (3 теста)
└── screenshots/           — скриншоты, генерируемые тестами
```

## 4. Установка

### 4.1 Предварительные требования
- Установленный Python 3.10 или новее
- Установленный браузер Google Chrome
- Доступ в интернет (для загрузки ChromeDriver и тестируемого сайта)

### 4.2 Команды установки

```bash
# Клонировать проект
git clone <>
cd auto-tests

# Создать виртуальное окружение
python -m venv venv

# Активировать окружение
# Windows:
venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt
```

## 5. Запуск тестов

### Запустить все тесты:
```bash
pytest
```

### Запустить отдельный модуль:
```bash
pytest tests/test_login.py
pytest tests/test_catalog.py
pytest tests/test_cart.py
pytest tests/test_checkout.py
```

### Запустить конкретный тест:
```bash
pytest tests/test_login.py::test_a1_successful_login
```

### Запуск с подробным выводом:
```bash
pytest -v -s
```

После выполнения тестов в директории `screenshots/` появятся
автоматически созданные скриншоты.

## 6. Покрытие требований задания

| Требование задания | Где реализовано |
|--------------------|-----------------|
| Заполнение полей ввода | `test_a1_successful_login`, `test_d1_fill_checkout_form` (поля логина, пароля, имени, фамилии, индекса) |
| Нажатие на кнопки | Во всех тестах — Login, Add to cart, Remove, Checkout, Continue, Finish |
| Снятие скриншота | `test_a1_successful_login`, `test_b2_scroll_to_last_product`, `test_b4_catalog_screenshot`, `test_c4_open_cart_page`, `test_d2_complete_purchase` |
| Скролл по локатору | `test_b2_scroll_to_last_product`, `test_d2_complete_purchase` (через `scrollIntoView`) |

## 7. Публикация проекта на GitHub

```bash
# Внутри директории проекта
git init
git add .
git commit -m "Lab 5: Selenium smoke tests for SauceDemo"
git branch -M main

# Создать пустой репозиторий на github.com (без README и .gitignore),
# скопировать его адрес и подставить ниже:
git remote add origin https://github.com/<your-username>/auto-tests.git
git push -u origin main
```

После публикации в качестве ответа на лабораторную указывается
полученная ссылка на репозиторий и приложенный файл `checklist.md`.

## 8. Сводные данные

- Всего тест-кейсов: **14**
- Заполнений полей ввода: **9**
- Кликов по кнопкам / элементам управления: **более 25**
- Снятых скриншотов: **6**
- Применений скролла по локатору: **2**
