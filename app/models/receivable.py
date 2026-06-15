from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class BankReceivable(Base):
    __tablename__ = "bank_receivables"
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=False)
    account_number = Column(String(100), nullable=False)
    bank_name = Column(String(255), nullable=False)
    due_date = Column(DateTime, nullable=True)
    amount = Column(Float, nullable=True)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    document = relationship("Document", back_populates="receivables")
