<h1 align="center">🚀 FastAPI — Сборник учебных Full-Stack проектов</h1>
<p align="center">
  <b>9 практических проектов: FastAPI (бэкенд) + Next.js (фронтенд)</b><br>
  <img src="https://img.shields.io/badge/python-3.10+-blue?logo=python">
  <img src="https://img.shields.io/badge/fastapi-%3E=0.100-green?logo=fastapi">
  <img src="https://img.shields.io/badge/next.js-14+-black?logo=nextdotjs">
  <img src="https://img.shields.io/badge/pnpm-package%20manager-orange?logo=pnpm">
</p>

---

## 📂 Структура репозитория

```
FastAPI/
├── TodoApp/          # Проект 1 — Full-Stack список задач (CRUD)
├── Blog/             # Проект 2 — Минималистичный блог с динамической маршрутизацией
├── WeatherApp/       # Проект 3 — Погодное приложение (прокси к OpenWeatherMap)
├── URL-Shortener/    # Проект 4 — Сокращатель ссылок с редиректами
├── Real-Time/        # Проект 5 — Голосование в реальном времени (polling)
├── Gallery/          # Проект 6 — Галерея с загрузкой изображений
├── JSON/             # Проект 7 — Гостевая книга с сохранением в JSON-файл
├── Product-Filter/   # Проект 8 — Каталог товаров с поиском и фильтрацией
└── SimpleAuth/       # Проект 9 — Простая токен-аутентификация
```

Каждая папка содержит:

- `backend/` — FastAPI-приложение (Python)
- `frontend/` — Next.js-приложение (TypeScript, Tailwind CSS)
- `README.md` — описание проекта и задание для студентов

---

## 📋 Обзор проектов

| #   | Папка                                | Описание                       | Ключевые концепции                                     |
| --- | ------------------------------------ | ------------------------------ | ------------------------------------------------------ |
| 1   | [`TodoApp`](./TodoApp)               | Full-Stack список задач        | CRUD, REST API, CORS                                   |
| 2   | [`Blog`](./Blog)                     | Минималистичный блог           | Динамическая маршрутизация Next.js (`[slug]`)          |
| 3   | [`WeatherApp`](./WeatherApp)         | Погода через OpenWeatherMap    | Прокси-запросы, `.env`, `httpx`                        |
| 4   | [`URL-Shortener`](./URL-Shortener)   | Сокращатель URL                | `RedirectResponse`, словарь как БД                     |
| 5   | [`Real-Time`](./Real-Time)           | Голосование в реальном времени | Polling (`setInterval`), in-memory state               |
| 6   | [`Gallery`](./Gallery)               | Галерея изображений            | Загрузка файлов (`UploadFile`, `StaticFiles`)          |
| 7   | [`JSON`](./JSON)                     | Гостевая книга                 | Персистентность данных в JSON-файл, `aiofiles`         |
| 8   | [`Product-Filter`](./Product-Filter) | Поиск и фильтрация товаров     | Query-параметры, реактивный UI, debouncing             |
| 9   | [`SimpleAuth`](./SimpleAuth)         | Простая аутентификация         | Токены, `Depends`, `localStorage`, защищённые маршруты |

---

## 🦄 Быстрый старт

**Общие требования:** Python 3.10+, Node.js 18+, [pnpm](https://pnpm.io/)

Каждый проект запускается по одной схеме:

### 1. Бэкенд (FastAPI)

```bash
cd <project>/backend
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux/macOS
pip install "fastapi[all]"
uvicorn main:app --reload
# → http://localhost:8000
```

### 2. Фронтенд (Next.js)

```bash
cd <project>/frontend
pnpm install
pnpm dev
# → http://localhost:3000
```

> ⚠️ Для **WeatherApp** дополнительно создайте `backend/.env` с ключом:  
> `OPENWEATHER_API_KEY="ВАШ_КЛЮЧ"`  
> и установите: `pip install httpx python-dotenv`

> ⚠️ Для **Gallery** дополнительно установите: `pip install python-multipart aiofiles`

> ⚠️ Для **JSON** создайте файл `backend/data/guestbook.json` с содержимым `[]`

---

## 📑 Полезные ссылки

- [Документация FastAPI](https://fastapi.tiangolo.com/ru/)
- [Документация Next.js](https://nextjs.org/docs)
- [Uvicorn](https://www.uvicorn.org/)
- [Pydantic](https://docs.pydantic.dev/)
- [pnpm](https://pnpm.io/)

---

## 🤝 Вклад

Pull Requests, предложения и замечания приветствуются!  
Для обсуждения создавайте issue или пишите напрямую [автору](https://github.com/rxritet).

---

<p align="center">
  <img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" alt="FastAPI" width="120"/>
</p>
