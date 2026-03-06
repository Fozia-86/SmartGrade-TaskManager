from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import SQLModel, Field, create_engine, Session, select
from typing import Optional, List
from contextlib import asynccontextmanager

# --- 1. Database Configuration ---
sqlite_url = "sqlite:///database.db"
connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

# --- 2. Schemas & Models ---
# Base Model (Common fields)
class TaskBase(SQLModel):
    title: str = Field(index=True)
    description: Optional[str] = Field(default=None)
    priority: str = Field(default="Medium")
    due_date: Optional[str] = Field(default=None)

# Database Table Model
class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    is_completed: bool = Field(default=False)

# API Create Model (Jo user data bhejega)
class TaskCreate(TaskBase):
    pass

# --- 3. Database Session Logic ---
def get_session():
    with Session(engine) as session:
        yield session

@asynccontextmanager
async def lifespan(app: FastAPI):
    # App start hote hi table banana
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(title="SmartGrade & Task Manager", lifespan=lifespan)

# --- 4. CRUD Routes ---

@app.get("/")
def home():
    return {"message": "SmartGrade API is running smoothly!"}

@app.post("/tasks/", response_model=Task)
def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    # TaskCreate ko actual Task model mein convert karna
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@app.get("/tasks/", response_model=List[Task])
def read_tasks(session: Session = Depends(get_session)):
    tasks = session.exec(select(Task)).all()
    return tasks

@app.patch("/tasks/{task_id}", response_model=Task)
def complete_task(task_id: int, session: Session = Depends(get_session)):
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db_task.is_completed = True
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    session.delete(task)
    session.commit()
    return {"status": "success", "message": f"Task {task_id} deleted"}