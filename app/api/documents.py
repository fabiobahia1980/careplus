from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models import Document, HealthcareClaim, BankReceivable, get_db

router = APIRouter(prefix="/documents", tags=["documents"])

@router.get("/")
async def get_documents(db: Session = Depends(get_db)):
    docs = db.query(Document).all()
    return docs

@router.get("/{id}")
async def get_document(id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@router.post("/")
async def create_document(doc: Document, db: Session = Depends(get_db)):
    db_doc = Document(**doc.dict())
    db.add(db_doc)
    db.commit()
    db.refresh(db_doc)
    return db_doc

@router.delete("/{id}")
async def delete_document(id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    db.query(HealthcareClaim).filter(HealthcareClaim.document_id == id).delete()
    db.query(BankReceivable).filter(BankReceivable.document_id == id).delete()
    db.delete(doc)
    db.commit()
    return {"message": "Document deleted"}
