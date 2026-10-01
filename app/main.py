from fastapi import FastAPI, Depends, HTTPException
from app.schemas.notification import NotificationCreate, NotificationResponse
from app import logging_config
from app.database import get_db
from sqlalchemy.orm import Session
from http import HTTPStatus
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
import logging
from app.services import notification_service

app = FastAPI()

logger = logging.getLogger(__name__)

@app.get("/")
def home():
    return {"message":"Notification Platform is running."}

@app.post("/notifications", response_model = NotificationResponse, status_code= HTTPStatus.CREATED)
def create_notification(notification: NotificationCreate, db: Session=Depends(get_db)):
    try:
        notification_row = notification_service.create_notification(notification, db)
    except IntegrityError:
        raise HTTPException(status_code=HTTPStatus.CONFLICT, detail="Notification couldn’t be created because of a conflict.")
    except SQLAlchemyError:
        raise HTTPException(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, detail="Unable to create notification due to an unexpected error.")
    return notification_row

@app.get("/notifications", response_model= list[NotificationResponse])
def get_notifications(db: Session = Depends(get_db)):
    notifications = notification_service.get_notifications(db)
    return notifications

