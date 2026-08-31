# Blogicum

Проект рассчитан на Python 3.14 и Django 5.2.16.

Блог с публикациями, категориями и локациями. Данные хранятся в базе и
управляются через админ-зону Django, view-функции получают их через ORM.

## Локальный запуск

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
pytest
flake8 blogicum
cd blogicum
python manage.py migrate
python manage.py loaddata ../db.json
python manage.py createsuperuser
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py runserver
```

Файл `requirements.txt` содержит только прямые зависимости задания и не
должен перезаписываться командой `pip freeze`.
