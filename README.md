# Анализатор страниц на FastAPI

[![hexlet-check](https://github.com/PanfilovYE/fullstack-python-project-317/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/PanfilovYE/fullstack-python-project-317/actions)

Создадите полноценное веб-приложение, которое выполняет запросы по сети и сохраняет данные в базу. Настроите CI и выполните деплой.

Учебный проект Хекслета: https://ru.hexlet.io/programs/fullstack-python
Как это должно работать: https://files.hexlet.app/a/vfyo3a

## Стек

- Python
- FastAPI
- uv
- ruff
- pytest

## Установка

```bash
git clone https://github.com/PanfilovYE/fullstack-python-project-317.git
cd fullstack-python-project-317
uv sync
```

Скопируйте `.env.example` в `.env` и заполните переменные:

```bash
cp .env.example .env
```

```
SECRET_KEY=your-secret-key
DATABASE_URL=your-database-url
```

## Использование

Запуск в режиме разработки (с автоперезагрузкой):

```bash
make dev
```

Запуск в продакшене:

```bash
make start
```

Линтер:

```bash
make lint
```

Тесты:

```bash
make test
```

Или напрямую через `uv`:

```bash
uv run fastapi dev --port 8000
uv run fastapi run --port 8000 --workers 4
uv run ruff check .
uv run pytest -vv
```

## Демо

Приложение: <!-- вставьте ссылку на задеплоенное приложение -->

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
Приложение: https://pythonproject-317-panfilovye.msk1.amvera.tech/

Приложение: https://pythonproject-317-panfilovye.msk1.amvera.tech/
