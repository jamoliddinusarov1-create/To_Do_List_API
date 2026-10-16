from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Формат строки подключения:
# postgresql://<username>:<password>@<host>:<port>/<db_name>
# Замени значения на свои реальные данные PostgreSQL:
DATABASE_URL = "postgresql://todo_user:1234@localhost:5432/todo_db"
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