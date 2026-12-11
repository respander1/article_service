# article_service

Практическая работа на Django. Небольшой сервис для просмотра, создания, редактирования и удаления статей, плюс простое API на JSON.

Основные ссылки после запуска:
- http://127.0.0.1:8000/articles/ - список статей
- http://127.0.0.1:8000/articles/create/ - создать статью
- http://127.0.0.1:8000/articles/1/edit/ - редактировать статью (вместо 1 нужный id)
- http://127.0.0.1:8000/api/articles/ - API для списка и создания (GET, POST)
- http://127.0.0.1:8000/api/articles/1/ - API для одной статьи (GET, PUT, DELETE)

Как запустить:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Проверка API через curl:
```bash
curl http://127.0.0.1:8000/api/articles/
curl -X POST http://127.0.0.1:8000/api/articles/ -H "Content-Type: application/json" -d '{"title": "Тестовая статья", "content": "Текст статьи"}'
```
