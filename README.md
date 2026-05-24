# Products Platform

Микросервисная платформа для управления и поиска товаров.

## Архитектура

```
┌──────────────────────┐         ┌───────────────────────┐
│  Purchase Service    │────────▶│   Search Service      │
│  :8000               │  HTTP   │   :8001               │
│                      │         │   (Elasticsearch)     │
│  - GET /products/    │         │                       │
│  - GET /products/{id}│         │  - GET /search/       │
│  - POST /{id}/purchase         │    products?query=    │
│  - GET /products/    │         │  - POST /search/      │
│    search/?query=    │         │    products (index)   │
└──────────┬───────────┘         └────────────┬──────────┘
           │ TCP/IP                           │ HTTP
           ▼                                  ▼
    ┌─────────────┐                  ┌─────────────────┐
    │  PostgreSQL │◀── ETL ─────────▶│  Elasticsearch  │
    │  :5432      │                  │  :9200          │
    └──────┬──────┘                  └─────────────────┘
           │ TCP/IP
    ┌──────▼──────┐
    │ Admin Panel │
    │ :8002       │
    └─────────────┘
```

## Сервисы

| Сервис | Порт | Описание |
|---|---|---|
| `purchase_service` | 8000 | Основной API для работы с товарами |
| `search_service` | 8001 | Полнотекстовый поиск через Elasticsearch |
| `admin_panel` | 8002 | CRUD управление товарами |
| `etl_service` | — | Синхронизация PostgreSQL → Elasticsearch |
| `postgres` | 5432 | Хранилище основных данных |
| `elasticsearch` | 9200 | Поисковый движок |

## Быстрый старт

```bash
# 1. Скопируйте переменные окружения
cp .env.example .env

# 2. Запустите все сервисы
docker-compose up --build -d

# 3. Проверьте работоспособность
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health
```

## API — Purchase Service (:8000)

### Получить все товары
```
GET /products/?offset=0&limit=100
```

### Получить товар по ID
```
GET /products/{product_id}
```

### Купить товар
```
POST /products/{product_id}/purchase
Content-Type: application/json

{ "quantity": 2 }
```

### Поиск товаров (через Search Service)
```
GET /products/search/?query=laptop
```

---

## API — Search Service (:8001)

### Поиск товаров
```
GET /search/products?query=wireless
```

### Индексировать товар
```
POST /search/products
Content-Type: application/json

{
  "product_id": 1,
  "product_name": "Laptop",
  "product_description": "High-performance laptop"
}
```

---

## API — Admin Panel (:8002)

### Список товаров
```
GET /admin/products/
```

### Создать товар
```
POST /admin/products/
Content-Type: application/json

{
  "product_name": "New Product",
  "product_description": "Description",
  "count_left": 10
}
```

### Обновить товар
```
PATCH /admin/products/{product_id}
Content-Type: application/json

{ "count_left": 20 }
```

### Удалить товар
```
DELETE /admin/products/{product_id}
```

---

## ETL процесс

ETL-сервис запускается автоматически и с интервалом `ETL_INTERVAL_SECONDS` (по умолчанию 60 сек):
- При первом запуске переносит **все** товары из PostgreSQL в Elasticsearch
- При последующих запусках — только **новые и обновлённые** записи (по полю `update_time`)

## Структура проекта

```
.
├── docker-compose.yml
├── .env.example
├── .env
├── requirements.txt          # Общий список зависимостей
├── init_db.sql               # Инициализация схемы PostgreSQL
├── purchase_service/         # Сервис покупок
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── api/              # FastAPI роутеры
│       ├── db/               # Сессия БД, репозитории
│       ├── models/           # SQLAlchemy модели
│       ├── schemas/          # Pydantic схемы
│       └── services/         # Бизнес-логика
├── search_service/           # Сервис поиска (Elasticsearch)
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── api/
│       ├── db/
│       ├── schemas/
│       └── services/
├── admin_panel/              # Панель администратора
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── api/
│       ├── db/
│       ├── models/
│       ├── schemas/
│       └── services/
└── etl_service/              # ETL PostgreSQL → Elasticsearch
    ├── Dockerfile
    ├── requirements.txt
    ├── config.py
    └── main.py
```

## Swagger UI

После запуска интерактивная документация доступна по адресам:
- Purchase Service: http://localhost:8000/docs
- Search Service: http://localhost:8001/docs
- Admin Panel: http://localhost:8002/docs
# python_practice_5
Homework
