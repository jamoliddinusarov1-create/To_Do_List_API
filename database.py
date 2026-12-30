import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Формат строки подключения:
# postgresql+psycopg2://<username>:<password>@<host>:<port>/<db_name>
# Значение берётся из файла .env (пример: .env.example), чтобы пароль не попадал в git
load_dotenv()
DATABASE_URL = os.environ.get("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL не задан. Скопируйте .env.example в .env")

# Движок SQLAlchemy, который управляет соединениями с БД
engine = create_engine(DATABASE_URL)

# Фабрика сессий. Через session мы будем делать запросы (добавить, найти, удалить)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс, от которого мы будем наследовать наши модели таблиц
Base = declarative_base()


# Dependency (зависимость) для FastAPI:
# Открывает сессию к БД для каждого HTTP-запроса и гарантированно закрывает её после ответа
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()