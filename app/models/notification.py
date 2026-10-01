from app.database import Base
from sqlalchemy import Column, Integer, String




class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True )
    recipient = Column(String)
    message = Column(String)
    status = Column(String)


