from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class HealthcareClaim(Base):
    __tablename__ = "healthcare_claims"
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=False)
    patient_name = Column(String(255), nullable=False)
    patient_id = Column(String(100), nullable=True)
    provider_name = Column(String(255), nullable=False)
    provider_id = Column(String(100), nullable=True)
    service_date = Column(DateTime, nullable=True)
    diagnosis_code = Column(String(50), nullable=True)
    procedure_code = Column(String(50), nullable=True)
    description = Column(Text, nullable=True)
    amount = Column(Float, nullable=True)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    document = relationship("Document", back_populates="claims")
