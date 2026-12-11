import os
from typing import Literal
from pydantic import Field, BaseModel
class TaskCreate(BaseModel):
        title: str = Field(min_length=3, max_length=100)
        description: str | None = Field(min_length=None, max_length=500)
        status: Literal["todo","in_progress","done"] = "todo"
        priority: Literal[" low", "medium", "high"] = "medium"
        is_completed: bool = False