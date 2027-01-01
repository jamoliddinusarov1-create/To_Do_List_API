from typing import List, Optional
from sqlalchemy import or_
from sqlalchemy.orm import Session
import models
import schemas


# 1. READ: Получить список задач с пагинацией (skip/limit)
def get_todos(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    is_completed: Optional[bool] = None,
    search: Optional[str] = None,
) -> List[models.TodoItem]:
    query = db.query(models.TodoItem)
    if is_completed is not None:
        query = query.filter(models.TodoItem.is_completed == is_completed)
    if search:
        # autoescape: символы % и _ ищутся как обычный текст
        query = query.filter(
            or_(
                models.TodoItem.title.icontains(search, autoescape=True),
                models.TodoItem.description.icontains(search, autoescape=True),
            )
        )
    # Без сортировки порядок строк в PostgreSQL не гарантирован, и страницы могут пересекаться
    return query.order_by(models.TodoItem.id).offset(skip).limit(limit).all()


# 2. READ: Получить одну задачу по её ID
def get_todo_by_id(db: Session, todo_id: int) -> Optional[models.TodoItem]:
    return db.query(models.TodoItem).filter(models.TodoItem.id == todo_id).first()


# 3. CREATE: Создать новую задачу
def create_todo(db: Session, todo: schemas.TodoCreate) -> models.TodoItem:
    # Превращаем схему Pydantic в объект модели SQLAlchemy
    db_todo = models.TodoItem(
        title=todo.title,
        description=todo.description,
        is_completed=todo.is_completed,
    )
    db.add(db_todo)       # Добавляем в сессию
    db.commit()           # Сохраняем транзакцию в БД
    db.refresh(db_todo)   # Обновляем объект (получаем присвоенный id)
    return db_todo


# 4. UPDATE: Обновить существующую задачу
def update_todo(
    db: Session, todo_id: int, todo_data: schemas.TodoUpdate
) -> Optional[models.TodoItem]:
    db_todo = get_todo_by_id(db, todo_id)
    if not db_todo:
        return None

    # Исключаем поля, которые клиент не передал (exclude_unset=True)
    update_data = todo_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(db_todo, field, value)

    db.commit()
    db.refresh(db_todo)
    return db_todo


# 5. DELETE: Удалить задачу
def delete_todo(db: Session, todo_id: int) -> Optional[models.TodoItem]:
    db_todo = get_todo_by_id(db, todo_id)
    if not db_todo:
        return None

    db.delete(db_todo)
    db.commit()
    return db_todo