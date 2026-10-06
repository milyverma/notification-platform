import pytest
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.services.notification_service import create_notification
from app.models.notification import Notification
from unittest.mock import patch
from app.exceptions import NotificationConflictError, NotificationCreationError


def test_create_notification(db):
    notification = NotificationCreate(
        recipient="milyv@test.com",
        message="Testing automated test for create_notification service")
    result = create_notification(notification,db)
    assert result.recipient == "milyv@test.com"
    assert result.message == "Testing automated test for create_notification service"
    assert result.status == "Pending"
    saved_notification = db.query(Notification).filter(Notification.id==result.id).first()
    assert saved_notification is not None


def test_create_notification_conflict(db):
    error = IntegrityError("statement","parameter",Exception("duplicate key"))


    with patch.object(db,"rollback") as mock_rollback:
        with patch.object(db, "commit", side_effect=error):
                notification = NotificationCreate(recipient="mily@abc.com",
                                                             message="test IntegrityError exception")
                with pytest.raises(NotificationConflictError):
                    create_notification(notification,db)
        mock_rollback.assert_called_once()



def test_create_notification_error(db):
    error = SQLAlchemyError("database failure")
    with patch.object(db, "rollback") as mock_rollback:
        with patch.object(db, "commit", side_effect = error):
             notification = NotificationCreate(recipient="mily@abc.com",
                                                             message="test SQLAlchemyError exception")
             with pytest.raises(NotificationCreationError):
                create_notification(notification, db)
        mock_rollback.assert_called_once()
























































