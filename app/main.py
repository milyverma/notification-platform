from fastapi import FastAPI, Depends
from starlette.responses import JSONResponse
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.database import get_db
from app.services import notification_service
from app.exceptions import NotificationCreationError, NotificationConflictError
from sqlalchemy.orm import Session
from http import HTTPStatus



app = FastAPI()


@app.get("/")
def home():
    return {"message":"Notification Platform is running."}

@app.post("/notifications", response_model = NotificationResponse, status_code= HTTPStatus.CREATED)
def create_notification(notification: NotificationCreate, db: Session=Depends(get_db)):
    notification_row = notification_service.create_notification(notification, db)
    return notification_row

@app.get("/notifications", response_model= list[NotificationResponse])
def get_notifications(db: Session = Depends(get_db)):
    notifications = notification_service.get_notifications(db)
    return notifications

''' exception handler decorator automatically catches this exception when it reaches the API layer 
& this function converts it to an HTTP Response'''
@app.exception_handler(NotificationConflictError)
def notification_conflict_handler(request,exc):
    return JSONResponse(status_code=HTTPStatus.CONFLICT, content = {"detail": "Notification cannot be created because of a conflict."})

@app.exception_handler(NotificationCreationError)
def notification_creation_handler(request,exc):
    return JSONResponse(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, content = {"detail": "Notification cannot be created because of an unknown error."})
