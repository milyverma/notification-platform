from sqlalchemy import create_engine, delete, StaticPool
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.models.notification import Notification
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import get_db



TEST_DATABASE_URL = "sqlite:///:memory:"
test_engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False}, poolclass=StaticPool)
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

@pytest.fixture
def client(db):
    def override_get_db():
        yield db
    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()






