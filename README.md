# Мини-сервис статей

Веб-сервис на Django для просмотра, создания, редактирования и удаления статей + простой JSON API.

## Ссылки

- http://127.0.0.1:8000/articles/ — список статей
- http://127.0.0.1:8000/articles/create/ — создание статьи
- http://127.0.0.1:8000/articles/1/edit/ — редактирование статьи
- http://127.0.0.1:8000/api/articles/ — API (GET, POST)
- http://127.0.0.1:8000/api/articles/1/ — API одной статьи (GET, PUT, DELETE)

## Запуск

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Примеры запросов к API

```bash
curl http://127.0.0.1:8000/api/articles/

curl -X POST http://127.0.0.1:8000/api/articles/ \
     -H "Content-Type: application/json" \
     -d '{"title": "Новая статья", "content": "Текст статьи"}'
```
