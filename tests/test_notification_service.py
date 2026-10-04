import pytest
from sqlalchemy import create_engine, delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.services.notification_service import create_notification
from app.models.notification import Notification
from unittest.mock import patch
from app.exceptions import NotificationConflictError

TEST_DATABASE_URL = "sqlite:///:memory:"
test_engine = create_engine(TEST_DATABASE_URL)
TestSessionLocal = sessionmaker(bind=test_engine)

Base.metadata.create_all(test_engine)

@pytest.fixture
def db():
    db = TestSessionLocal()
    try:
        db.execute(delete(Notification))
        db.commit()
        yield db
    finally:
        db.close()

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
    notification_row = Notification(id = 1, recipient = "mily@abc.com",
                                    message="Adding a test row in DB.", status ="Pending")
    db.add(notification_row)
    db.commit()
    error = IntegrityError("statement","parameter",Exception("duplicate key"))


    with patch.object(db,"rollback") as mock_rollback:
        with patch.object(db, "commit", side_effect=error):
                notification_row = Notification(id=1, recipient="mily@abc.com",
                                                message="Trying to add a duplicate primary key.", status="Pending")
                with pytest.raises(NotificationConflictError):
                    create_notification(notification_row,db)
        mock_rollback.assert_called_once()



