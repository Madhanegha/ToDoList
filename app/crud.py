from sqlalchemy.orm import Session
from . import models, schemas

# Create a task
def create_task(db: Session, task: schemas.TaskCreate):
    db_task = models.Task(
        title=task.title,
        description=task.description,
        completed=task.completed
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

# Get all tasks
def get_tasks(db: Session):
    return db.query(models.Task).all()

# Get a task by ID
def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()

# Update a task
def update_task(db: Session, task_id: int, updated_task: schemas.TaskCreate):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task:
        task.title = updated_task.title
        task.description = updated_task.description
        task.completed = updated_task.completed
        db.commit()
        db.refresh(task)
    return task

# Delete a task
def delete_task(db: Session, task_id: int):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()
    return task