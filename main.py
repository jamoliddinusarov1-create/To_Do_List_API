from typing import List, Optional
from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import engine, get_db

# Автоматически создаём таблицы в базе данных при старте приложения
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="To-Do List API",
    description="Учебный API для управления списком задач",
    version="1.0.0",
)


# 1. Получить все задачи
@app.get("/todos/", response_model=List[schemas.TodoResponse], tags=["Todos"])
def read_todos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    is_completed: Optional[bool] = Query(None, description="Фильтр по статусу"),
    search: Optional[str] = Query(None, description="Поиск в заголовке и описании"),
    db: Session = Depends(get_db),
):
    return crud.get_todos(
        db, skip=skip, limit=limit, is_completed=is_completed, search=search
    )


# 2. Получить задачу по ID
@app.get("/todos/{todo_id}", response_model=schemas.TodoResponse, tags=["Todos"])
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = crud.get_todo_by_id(db, todo_id=todo_id)
    if db_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с id={todo_id} не найдена",
        )
    return db_todo


# 3. Создать новую задачу
@app.post(
    "/todos/",
    response_model=schemas.TodoResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Todos"],
)
def create_todo(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    return crud.create_todo(db=db, todo=todo)


# 4. Обновить задачу по ID (PUT/PATCH)
@app.patch("/todos/{todo_id}", response_model=schemas.TodoResponse, tags=["Todos"])
def update_todo(
    todo_id: int, todo_data: schemas.TodoUpdate, db: Session = Depends(get_db)
):
    updated_todo = crud.update_todo(db, todo_id=todo_id, todo_data=todo_data)
    if updated_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с id={todo_id} не найдена",
        )
    return updated_todo


# 5. Удалить задачу по ID
@app.delete(
    "/todos/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Todos"],
)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    deleted_todo = crud.delete_todo(db, todo_id=todo_id)
    if deleted_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с id={todo_id} не найдена",
        )
    return None