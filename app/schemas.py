from pydantic import BaseModel

# Schema for creating a task
class TaskCreate(BaseModel):
    title: str
    description: str
    completed: bool = False

# Schema for reading a task (response)
class Task(TaskCreate):
    id: int

    class Config:
        from_attributes = True
