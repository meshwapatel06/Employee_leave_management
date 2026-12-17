from fastapi import APIRouter, Response
from models.leaveRequestModel import LeaveRequest

leaves= []


#create leave

def create_leave_controller(leave: LeaveRequest, response: Response):
    try:
        for l in leaves:
            if l.request_id == leave.request_id:
                response.status_code = 400
                return {'isSuccess':False, 'message' : 'Leave Request ID already exists'}
        leaves.append(leave)
        response.status_code = 201
        return {'isSuccess':True, 'message' : 'Leave Request Created Successfully', 'leave': leave}
    except Exception as e:
        print(e)
        response.status_code = 500
        return{'isSuccess' : False, 'message' : str(e)}


#get leave

def get_leave_controller(response: Response, leave_type: str = None):
    try:
        response.status_code = 200
        if leave_type:
            leave_list = [leave for leave in leaves if leave.leave_type.lower() == leave_type.lower()]
        else:
            leave_list = leaves
        return {'isSuccess':True, 'message' : 'Leave Requests Display Successfully', 'leaves': leave_list}
    except Exception as e:
        response.status_code = 500
        return{'isSuccess' : False, 'message' : 'Error Displaying Leave Requests'}


def get_leaveID_controller(request_id: int, response: Response):
    try:
        response.status_code = 200
        for leave in leaves:
            if leave.request_id == request_id:
                return {'isSuccess':True,  'leave': leave}

        response.status_code = 404
        return {'message' : 'Leave Request not found', 'isSuccess' : False}
    except Exception as e:
        print(e)
        response.status_code = 500
        return{'isSuccess' : False, 'message' : 'Error Fetching Leave Request'}


def update_leave_status_controller(request_id: int, status: str, response: Response):
    try:
        for leave in leaves:
            if leave.request_id == request_id:
                if status not in ['approved', 'rejected']:
                    response.status_code = 400
                    return {'isSuccess': False, 'message': 'Status must be approved or rejected'}
                leave.status = status
                response.status_code = 200
                return {'isSuccess': True, 'message': 'Leave Request Status Updated Successfully', 'leave': leave}

        response.status_code = 404
        return {'message': 'Leave Request not found', 'isSuccess': False}
    except Exception as e:
        print(e)
        response.status_code = 500
        return {'isSuccess': False, 'message': str(e)}
