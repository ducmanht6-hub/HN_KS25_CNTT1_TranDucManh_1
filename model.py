from sqlalchemy import Column, Integer, String
from database import Base

class StudentModel(Base):
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(50), nullable=False)
    class_name= Column(String(50), nullable=False)
    email = Column(String(50), nullable=False)
    phone_number = Column(String(50), nullable=False)