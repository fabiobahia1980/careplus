from fastapi import APIRouter, UploadFile, File, HTTPException, Depends, status, Form
from sqlalchemy.orm import Session
from typing import List
from app.models import Document, get_db
from app.services import ocr
from app.utils import file_handler
import os

router = APIRouter(prefix="/upload", tags=["upload"])

@router.post("/single")
async def upload_single(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")
    
    try:
        # Save uploaded file
        file_path = file_handler.save_file(file.filename, file.file)
        
        # Perform OCR
        ocr_path, content, extracted_data = ocr.process_pdf(file_path)
        
        # Create document record
        doc = Document(
            filename=file.filename,
            original_path=file_path,
            ocr_path=ocr_path,
            content=content,
            extracted_data=extracted_data,
            status="completed"
        )
        db.add(doc)
        db.commit()
        db.refresh(doc)
        
        return {"id": doc.id, "filename": doc.filename, "status": doc.status}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/batch")
async def upload_batch(
    files: List[UploadFile] = File(...),
    db: Session = Depends(get_db)
):
    results = []
    for file in files:
        if not file.filename:
            raise HTTPException(status_code=400, detail="No filename provided")
        
        try:
            file_path = file_handler.save_file(file.filename, file.file)
            ocr_path, content, extracted_data = ocr.process_pdf(file_path)
            
            doc = Document(
                filename=file.filename,
                original_path=file_path,
                ocr_path=ocr_path,
                content=content,
                extracted_data=extracted_data,
                status="completed"
            )
            db.add(doc)
            db.commit()
            db.refresh(doc)
            results.append({"id": doc.id, "filename": doc.filename, "status": doc.status})
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error processing {file.filename}: {str(e)}")
    
    return results
