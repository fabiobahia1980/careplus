from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    original_path = Column(String(500), nullable=False)
    ocr_path = Column(String(500), nullable=True)
    content = Column(Text, nullable=True)
    extracted_data = Column(Text, nullable=True)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    claims = relationship("HealthcareClaim", back_populates="document", cascade="all, delete-orphan")
    receivables = relationship("BankReceivable", back_populates="document", cascade="all, delete-orphan")
