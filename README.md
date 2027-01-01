# To-Do List API

Vazifalar ro'yxatini boshqarish uchun o'quv REST API: vazifa qo'shish, ko'rish, tahrirlash va o'chirish.

## Texnologiyalar

Python, FastAPI, SQLAlchemy, PostgreSQL, Pydantic, pytest

## Ishga tushirish

PostgreSQL ishlab turishi kerak. Avval baza va foydalanuvchi yarating (`psql` ichida):

```sql
CREATE USER todo_user WITH PASSWORD 'password';
CREATE DATABASE todo_db OWNER todo_user;
```

Keyin:

```bash
git clone https://github.com/jamoliddinusarov1-create/To_Do_List_API.git
cd To_Do_List_API

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env   # parolni o'zingizniki bilan almashtiring
uvicorn main:app --reload
```

Jadval dastur birinchi marta ishga tushganda avtomatik yaratiladi.

Swagger hujjati: http://127.0.0.1:8000/docs

## Endpointlar

| Metod | Manzil | Vazifasi |
|---|---|---|
| GET | `/todos/` | Vazifalar ro'yxati (`skip`, `limit` 1 dan 100 gacha, `is_completed` va `search` bo'yicha filtr) |
| GET | `/todos/{todo_id}` | Bitta vazifa |
| POST | `/todos/` | Vazifa qo'shish |
| PATCH | `/todos/{todo_id}` | Vazifani qisman tahrirlash |
| DELETE | `/todos/{todo_id}` | Vazifani o'chirish |

Sarlavha (`title`) bo'sh bo'lmasligi va 100 belgidan oshmasligi kerak.

## Testlar

Testlar xotiradagi SQLite bazasida ishlaydi, PostgreSQL kerak emas.

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Loyiha tuzilishi

```
main.py       # endpointlar
crud.py       # baza bilan ishlash
models.py     # SQLAlchemy modeli
schemas.py    # Pydantic sxemalari
database.py   # bazaga ulanish
tests/        # testlar
```
