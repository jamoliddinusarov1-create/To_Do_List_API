from typing import Annotated, Optional
from pydantic import BaseModel, ConfigDict, StringConstraints, field_validator

# Заголовок: не пустой и не длиннее колонки title в базе (String(100))
Title = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)
]


# Базовые поля задачи, общие для всех схем
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: bool = False


# Схема для СОЗДАНИЯ задачи (клиент присылает эти данные)
class TodoCreate(TodoBase):
    title: Title


# Схема для ОБНОВЛЕНИЯ задачи (все поля необязательные)
class TodoUpdate(BaseModel):
    title: Optional[Title] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None

    # Поле можно не передавать, но явный null для этих полей недопустим
    @field_validator("title", "is_completed")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("Поле не может быть null")
        return value


# Схема для ОТВЕТА клиенту (включает id из базы данных)
class TodoResponse(TodoBase):
    id: int

    # Позволяет Pydantic читать данные напрямую из объектов SQLAlchemy
    model_config = ConfigDict(from_attributes=True)