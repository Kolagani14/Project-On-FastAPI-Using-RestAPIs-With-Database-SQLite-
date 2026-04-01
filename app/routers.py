from fastapi import APIRouter
from app.dependencies import session_depends
from sqlmodel import select
from app.user_model import Task
router=APIRouter()
@router.get("/")
def home():
    return "API running"
@router.post("/tasks",response_model=Task)
def create_task(task:Task,session:session_depends):
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@router.get("/tasks",response_model=list[Task])
def read_task(session:session_depends):
    return session.exec(select(Task)).all()

@router.get("/tasks/{task_id}",response_model=Task)
def get_task_id(task_id:int,session:session_depends):
    task=session.get(Task,task_id)
    return task

@router.put("/tasks/{task_id}",response_model=Task)
def get_task_id(task_id:int,update:Task,session:session_depends):
    task=session.get(Task,task_id)
    task.name=update.name
    if not task:
        return {"message": "Not found"}
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@router.delete("/tasks/{task_id}",response_model=Task)
def get_task_id(task_id:int,session:session_depends):
    task=session.get(Task,task_id)
    if not task:
        return {"message": "Not found"}
    session.delete(task)
    session.commit()
    return {"message": "Deleted"}