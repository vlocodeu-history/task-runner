import time
from sqlmodel import Session
from app.models.task import Task, TaskStatus

def run_task(task_id, engine):
    from app.database import engine as db_engine

    print(f"Worker: Starting task {task_id}")
    with Session(db_engine) as session:
        task = session.get(Task, task_id)
        if not task:
            print(f"Worker: Task {task_id} not found")
            return

        task.status = TaskStatus.running
        session.add(task)
        session.commit()
        session.refresh(task)
        execution_time = task.execution_time

    print(f"Worker: Sleeping for {execution_time}s")
    time.sleep(execution_time)

    with Session(db_engine) as session:
        task = session.get(Task, task_id)
        task.status = TaskStatus.completed
        task.logs += "\nCompleted"
        session.add(task)
        session.commit()
        print(f"Worker: Task {task_id} completed")
