from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from database import Base

# Blog Table 
class Blog(Base):
    __tablename__ = "blogs"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    user_id = Column(Integer, nullable=False)
    