from fastapi import FastAPI,Response
from pydantic import BaseModel,Field
from typing import Optional

app = FastAPI()

class LeaveRequest(BaseModel):
    request_id: int
    employee_name: str
    leave_type: str
    days: int = Field(gt=0)
    status: str = "pending"
