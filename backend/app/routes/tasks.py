from typing import Annotated, Literal

from fastapi import APIRouter
from pydantic import BaseModel, StringConstraints

from app.services import task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])

Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]


class TaskCreate(BaseModel):
    title: Title
    status: Literal["Pending", "Done"] = "Pending"


@router.get("")
def get_tasks():
    return task_service.list_tasks()


@router.post("", status_code=201)
def add_task(task: TaskCreate):
    return task_service.create_task(task.title, task.status)


@router.delete("/{task_id}")
def delete_task(task_id: str):
    task_service.delete_task(task_id)
    return {"message": "Task deleted successfully"}
