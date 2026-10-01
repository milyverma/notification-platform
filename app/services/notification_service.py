from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy import select
from app.schemas.notification import NotificationCreate
from app.models.notification import Notification
import logging
from app import logging_config


logger = logging.getLogger(__name__)

def create_notification(notification: NotificationCreate, db: Session):
    notification_row = Notification(recipient = notification.recipient, message = notification.message, status = "Pending")
    try:
        db.add(notification_row)
        db.commit()
    #error due to duplicate primary keys.
    except IntegrityError:
        db.rollback()
        logger.exception("Notification couldn't be created due to integrity error!")
        raise
    #Any other error
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Notification couldn't be created due to an unexpected error!")
        raise
    return notification_row


def get_notifications(db:Session):
    statement = select(Notification)
    result = db.execute(statement)
    notifications = result.scalars().all()
    return notifications


