from sqlalchemy import Column, DateTime, Integer, String, Float, Text, DateTime
from app.database.database import Base
from datetime import datetime


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(Text)
    price = Column(Float)
    stock = Column(Integer)
    date = Column(DateTime, default=datetime.utcnow)