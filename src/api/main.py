from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import engine, Base, get_db
from .models import Document, DocumentStatus
from pydantic import BaseModel

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

class DocumentRequest(BaseModel):
    content: str

@app.post("/submit")
def submit_document(request: DocumentRequest, db: Session = Depends(get_db)):
    """
    Receives a request (link or text) and saves it to the database with status='pending'.
    """
    new_doc = Document(content=request.content, status=DocumentStatus.pending)
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)

    return {"message": "Saved successfully"}
