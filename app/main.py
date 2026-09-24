from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from .database import Notification, get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from http import HTTPStatus
from sqlalchemy.exc import SQLAlchemyError



app = FastAPI()

''' Create Pydantic Model to define the shape of data the requests expect'''
class NotificationCreate(BaseModel):
    recipient: str
    message: str

''' Pydantic model for response'''
class NotificationResponse(BaseModel):
    id: int
    recipient: str
    message: str
    status: str


@app.get("/")
def home():
    return {"message":"Notification Platform is running."}

@app.post("/notifications", response_model = NotificationResponse, status_code= HTTPStatus.CREATED)
def create_notification(notification: NotificationCreate, db: Session=Depends(get_db)):
    notification_row = Notification(recipient=notification.recipient, message=notification.message, status="Pending")
    try:
        db.add(notification_row)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    return notification_row

@app.get("/notifications", response_model= list[NotificationResponse])
def get_notifications(db: Session = Depends(get_db)):
    statement = select(Notification)
    result = db.execute(statement)
    notifications = result.scalars().all()
    return notifications

