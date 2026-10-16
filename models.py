from sqlalchemy import Boolean, Column, Integer, String, Text
from database import Base


class TodoItem(Base):
    # Имя таблицы в PostgreSQL
    __tablename__ = "todos"

    # Уникальный ID задачи (первичный ключ, генерируется автоматически)
    id = Column(Integer, primary_key=True, index=True)

    # Заголовок задачи (обязательное поле)
    title = Column(String(100), nullable=False)

    # Подробное описание задачи (необязательное поле)
    description = Column(Text, nullable=True)

    # Статус выполнения (по умолчанию задача не выполнена)
    is_completed = Column(Boolean, default=False)