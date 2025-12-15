from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlmodel import Session, select
from app.database import get_db
from app.models.task import Task
from app.models.user import User
from app.schemas.task import TaskCreate
from app.core.worker import run_task
from app.routes.auth import get_current_user
import uuid

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("")
def create_task(
    data: TaskCreate, 
    background_tasks: BackgroundTasks, 
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = Task(**data.dict(), user_id=current_user.id)
    db.add(task)
    db.commit()
    db.refresh(task)

    background_tasks.add_task(run_task, task.id, None)
    return task

@router.get("")
def list_tasks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return db.exec(select(Task).where(Task.user_id == current_user.id)).all()


@router.get("/{task_id}")
def task_detail(
    task_id: uuid.UUID, 
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.delete("/{task_id}")
def delete_task(
    task_id: uuid.UUID, 
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"ok": True}

@router.put("/{task_id}")
def update_task(
    task_id: uuid.UUID, 
    data: TaskCreate, 
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task_data = data.dict(exclude_unset=True)
    for key, value in task_data.items():
        setattr(task, key, value)
        
    db.add(task)
    db.commit()
    db.refresh(task)
    return task
