
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class TaskUpdate(BaseModel):
    title: str
    completed: bool


tasks = [
    {"id": 1, "title": "Learn Python", "completed": True},
    {"id": 2, "title": "Learn FastAPI", "completed": False},
    {"id": 3, "title": "Practice API", "completed": False}
]


def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_one_task(task_id: int):
    return find_task(task_id)


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskUpdate):

    task = find_task(task_id)

    task["title"] = updated_task.title
    task["completed"] = updated_task.completed

    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    task = find_task(task_id)

    tasks.remove(task)

    return {"message": "Task deleted successfully"}
