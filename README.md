# Async Web Crawler

Асинхронное приложение на Python для сбора и выдачи данных страниц из интернета.  
Используется стек **FastAPI + PostgreSQL + SQLAlchemy (async)** с запуском в Docker.

---

## Возможности

- Асинхронный обход страниц по ссылкам (BFS) с ограничением глубины и параллелизма
- Сохранение:
  - URL
  - Заголовок (`title`)
  - HTML-контент
- HTTP API:
  - Список страниц с поиском, сортировкой и пагинацией
  - Получение HTML конкретной страницы
  - Запуск обхода сайта с контролем глубины и concurrency
- Работает полностью асинхронно

---

## 📂 Структура проекта

```

app/
├── crawler.py            # логика обхода сайтов
├── db.py                 # асинхронное подключение к PostgreSQL
├── lifespan.py           # lifespan handler FastAPI
├── main.py               # запуск FastAPI приложения
├── models/               # модели SQLAlchemy
│   └── page.py
├── repositories/         # слой доступа к БД (Repository)
│   └── page.py
├── dependencies/         # Зависимости (для пагинации)
│   └── pagination.py
├── routers/              # маршруты API
│   ├── crawl.py
│   ├── pages.py
│   └── router.py         # объединяет все роутеры
├── schemas/              # Pydantic схемы
│   ├── crawl.py
│   └── page.py
├── utils/                # вспомогательные функции
│   ├── parse_html.py
│   └── normalize_url.py
├── settings.py           # конфигурация приложения

```

---

## Настройка окружения

1. Создайте `.env` файл в корне проекта:

```

DB_ENGINE=postgresql+asyncpg
DB_HOST=db
DB_PORT=5432
DB_NAME=crawler
DB_USER=postgres
DB_PASSWORD=postgres

````

## Запуск через Docker Compose

1. Поднять контейнеры:

```bash
docker compose up --build
```

2. Доступ к API:

```
http://localhost:8000/docs
```

---

## Советы по эксплуатации

* Контейнер Postgres должен быть доступен перед стартом FastAPI (lifespan ждёт подключения)
* Для больших обходов используйте разумные `depth` и `concurrency`
* Swagger UI (`/docs`) позволяет тестировать API прямо в браузере

---
