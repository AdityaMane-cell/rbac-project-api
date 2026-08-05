from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

def create_task(db: Session, payload: TaskCreate, owner_id: int) -> Task:
    