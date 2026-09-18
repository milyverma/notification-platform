from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

''' Create Pydantic Model to define the shape of data the requests expect'''
class NotificationCreate(BaseModel):
    recipient: str
    message: str

@app.get("/")
def home():
    return {"message":"Notification Platform is running."}

@app.post("/notifications")
def create_notification(notification: NotificationCreate):

    return {"recipient": notification.recipient, "message": notification.message}





