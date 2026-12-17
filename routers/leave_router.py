from fastapi import APIRouter,Response,Body
from models.leaveRequestModel import LeaveRequest
from contollers.leave_controller import create_leave_controller, get_leave_controller,get_leaveID_controller,update_leave_status_controller

LeaveRouter = APIRouter(
    prefix = '/leaves', # Common URL
    tags = ['leaves'] # Grouping in Swagger /docs
)

# Create leave request
@LeaveRouter.post('')
def create_leave(leave: LeaveRequest, response: Response):
    return create_leave_controller(leave,response)

# Get leave requests
@LeaveRouter.get('')
def get_leaves(response: Response, leave_type: str = None):
    return get_leave_controller(response,leave_type)

# Get by ID
@LeaveRouter.get('/{request_id}')
def get_leaveID(request_id: int, response: Response):
    return get_leaveID_controller(request_id,response)

# Update leave status
@LeaveRouter.patch('/{request_id}/status')
def update_leave_status(request_id: int, response: Response, status: str = Body(...)):
    return update_leave_status_controller(request_id,status,response)
