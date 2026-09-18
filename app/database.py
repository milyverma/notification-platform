from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base



DATABASE_URL = "sqlite:///../notification.db"
engine = create_engine(DATABASE_URL)

Base = declarative_base()

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True )
    recipient = Column(String)
    message = Column(String)
    status = Column(String)


Base.metadata.create_all(engine)

