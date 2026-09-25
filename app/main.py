from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel

from . import logging_config
from .database import Notification, get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from http import HTTPStatus
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
import logging


app = FastAPI()

logger = logging.getLogger(__name__)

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
    except IntegrityError as e:
        db.rollback()
        logger.exception("Notification could not be created due to Integrity Error!")
        raise HTTPException(status_code=HTTPStatus.CONFLICT, detail="Notification couldn’t be created because of a conflict.")
    except SQLAlchemyError as e:
        db.rollback()
        logger.exception("Notification could not be created due to an unexpected error!")
        raise HTTPException(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, detail="Unable to create notification due to an unexpected error.")
    return notification_row

@app.get("/notifications", response_model= list[NotificationResponse])
def get_notifications(db: Session = Depends(get_db)):
    statement = select(Notification)
    result = db.execute(statement)
    notifications = result.scalars().all()
    return notifications

