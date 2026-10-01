from pydantic import BaseModel


''' Pydantic model to define the shape of data the requests expect and validate data '''
class NotificationCreate(BaseModel):
    recipient: str
    message: str

''' Pydantic model for response '''
class NotificationResponse(BaseModel):
    id: int
    recipient: str
    message: str
    status: str