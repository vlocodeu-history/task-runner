from sqlmodel import SQLModel, Field
from enum import Enum
from typing import Optional
from datetime import datetime
import uuid

class TaskStatus(str, Enum):
    pending = "Pending"
    running = "Running"
    completed = "Completed"
    failed = "Failed"

class TaskType(str, Enum):
    notification = "notification"
    processing = "processing"

class Task(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str
    type: TaskType
    execution_time: int
    status: TaskStatus = TaskStatus.pending
    attempts: int = 0
    logs: Optional[str] = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)
    user_id: uuid.UUID = Field(foreign_key="user.id")
