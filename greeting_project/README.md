# Greeting App — Django

Веб-приложение на Django, которое приветствует пользователей по имени.

## Функционал

- Форма ввода имени с кнопкой «Submit»
- Сохранение имён в базе данных (SQLite)
- Персонализированное приветствие на главной странице
- Валидация: пустое поле, пробелы, превышение длины
- CSRF-защита (встроена в Django)
- Адаптивный CSS-дизайн

## Структура проекта

```
greeting_project/
├── manage.py
├── requirements.txt
├── greeting_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── greeter/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── templates/
    │   └── greeter/
    │       └── index.html
    └── static/
        └── greeter/
            └── style.css
```

## Запуск проекта

```bash
# 1. Создать и активировать виртуальное окружение
python -m venv venv
source venv/bin/activate      # Linux/macOS
# venv\Scripts\activate       # Windows

# 2. Установить зависимости
pip install -r requirements.txt

# 3. Применить миграции
python manage.py migrate

# 4. Запустить сервер
python manage.py runserver
```

Открыть в браузере: http://127.0.0.1:8000/

## Панель администратора (опционально)

```bash
python manage.py createsuperuser
# Затем открыть http://127.0.0.1:8000/admin/
```
