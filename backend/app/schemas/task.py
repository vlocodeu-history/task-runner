from pydantic import BaseModel
from enum import Enum

class TaskType(str, Enum):
    notification = "notification"
    processing = "processing"

class TaskCreate(BaseModel):
    name: str
    type: TaskType
    execution_time: int
