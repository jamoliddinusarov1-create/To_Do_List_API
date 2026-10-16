from typing import Optional
from pydantic import BaseModel, ConfigDict


# Базовые поля задачи, общие для всех схем
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: bool = False


# Схема для СОЗДАНИЯ задачи (клиент присылает эти данные)
class TodoCreate(TodoBase):
    pass


# Схема для ОБНОВЛЕНИЯ задачи (все поля необязательные)
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


# Схема для ОТВЕТА клиенту (включает id из базы данных)
class TodoResponse(TodoBase):
    id: int

    # Позволяет Pydantic читать данные напрямую из объектов SQLAlchemy
    model_config = ConfigDict(from_attributes=True)