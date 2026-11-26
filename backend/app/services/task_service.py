from bson import ObjectId
from pymongo.errors import PyMongoError

from app.database.connection import get_tasks_collection
from app.services.errors import ServiceError


def list_tasks() -> list:
    try:
        tasks = []
        for task in get_tasks_collection().find():
            task["_id"] = str(task["_id"])
            tasks.append(task)
        return tasks
    except PyMongoError:
        raise ServiceError("Database is unavailable.", 503)


def create_task(title: str, status: str = "Pending") -> dict:
    task = {"title": title, "status": status}

    try:
        result = get_tasks_collection().insert_one(task)
    except PyMongoError:
        raise ServiceError("Database is unavailable.", 503)

    return {"_id": str(result.inserted_id), "title": title, "status": status}


def delete_task(task_id: str) -> None:
    if not ObjectId.is_valid(task_id):
        raise ServiceError("Invalid task id.", 400)

    try:
        result = get_tasks_collection().delete_one({"_id": ObjectId(task_id)})
    except PyMongoError:
        raise ServiceError("Database is unavailable.", 503)

    if result.deleted_count == 0:
        raise ServiceError("Task not found.", 404)
