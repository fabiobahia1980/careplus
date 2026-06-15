from fastapi import FastAPI
from app.models import Base, engine
from app.api import documents, upload

app = FastAPI(title="CarePlus OCR API", version="1.0.0")

# Create database tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(documents.router)
app.include_router(upload.router)

@app.get("/")
async def root():
    return {"message": "CarePlus OCR API", "version": "1.0.0"}
