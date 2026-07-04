from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_admin
from app.db.database import get_db
from app.models.task import Task
from app.models.user import User
from app.schemas.task import TaskResponse
from app.schemas.user import UserResponse
from app.services.task_service import delete_task

router = APIRouter()


@router.get("/users", response_model=list[UserResponse])
def list_all_users(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin),
):
    return list(db.scalars(select(User).order_by(User.created_at.desc())).all())


@router.get("/tasks", response_model=list[TaskResponse])
def list_all_tasks(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin),
):
    return list(db.scalars(select(Task).order_by(Task.created_at.desc())).all())


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def admin_delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin),
):
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    delete_task(db, task)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
