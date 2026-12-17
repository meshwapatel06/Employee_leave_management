from fastapi import FastAPI
from routers.leave_router import LeaveRouter

app = FastAPI()
app.include_router(LeaveRouter)
