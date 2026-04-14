from sqlalchemy import Column, Integer, String
from app.database.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), index=True)
    email = Column(String(255), unique=True, index=True)
    city = Column(String(100), index=True)
    country = Column(String(100), index=True)
    phone_number = Column(String(20), unique=True, index=True)
    password = Column(String(255))
    


