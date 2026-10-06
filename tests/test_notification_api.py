from unittest.mock import patch
from app.exceptions import NotificationConflictError, NotificationCreationError


def test_create_notification_api(client):
    response = client.post("/notifications", json={"recipient":"mily@abc.com",
                                                   "message":"API test create notification"})
    assert response.status_code == 201
    assert response.json()["id"] is not None
    assert response.json()["recipient"] == "mily@abc.com"
    assert response.json()["message"] == "API test create notification"
    assert response.json()["status"] == "Pending"

def test_get_notifications_api(client):
    client.post("/notifications", json={"recipient":"mily@abc.com",
                                                   "message":"API test create notification"})

    response = client.get("/notifications")
    assert response.status_code == 200
    notification= response.json()[0]
    assert notification["id"] is not None
    assert notification["recipient"] == "mily@abc.com"
    assert notification["message"] == "API test create notification"
    assert notification["status"] == "Pending"


def test_create_notification_missing_message(client):
    response = client.post("/notifications", json={"recipient":"mily@abc.com"})
    assert response.status_code == 422

def test_create_notification_invalid_recipient(client):
    response = client.post("/notifications", json={"recipient":1234, "message":"API validation test"})
    assert response.status_code == 422

def test_create_notification_conflict(client):

    with patch("app.main.notification_service.create_notification",  side_effect=NotificationConflictError()):
        response = client.post("/notifications", json={"recipient":"mily@abc.com",
                                                       "message":"API test create notification"})

        assert response.status_code == 409
        assert response.json() == {"detail":"Notification cannot be created because of a conflict."}


def test_notification_creation_error(client):
    with patch("app.main.notification_service.create_notification", side_effect=NotificationCreationError()):
        response = client.post("/notifications", json={"recipient":"mily@abc.com",
                                                       "message":"API test create notification"})
        assert response.status_code == 500
        assert response.json() == {"detail": "Notification cannot be created because of an unknown error."}

