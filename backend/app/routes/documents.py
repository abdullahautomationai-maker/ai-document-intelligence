import os
import shutil
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from pydantic import BaseModel
from app.database import get_db
from app.models.document import Document
from app.tasks import process_document
from app.services import ai_service

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    filepath = os.path.join(UPLOAD_DIR, file.filename)
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    doc = Document(
        filename=file.filename,
        filepath=filepath,
        status="queued"
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)

    process_document.delay(doc.id)

    return {
        "message": "File uploaded successfully",
        "document_id": doc.id,
        "status": doc.status
    }


@router.get("/")
def list_documents(search: str = Query(None), db: Session = Depends(get_db)):
    query = db.query(Document)
    if search:
        query = query.filter(Document.filename.ilike(f"%{search}%"))
    docs = query.order_by(Document.created_at.desc()).all()
    return docs


@router.get("/{document_id}")
def get_document(document_id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == document_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc


@router.delete("/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == document_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    if os.path.exists(doc.filepath):
        os.remove(doc.filepath)

    db.delete(doc)
    db.commit()
    return {"message": "Document deleted successfully"}


class QuestionRequest(BaseModel):
    question: str


@router.post("/{document_id}/ask")
def ask_question(document_id: int, request: QuestionRequest, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == document_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    if doc.status != "completed":
        raise HTTPException(status_code=400, detail=f"Document is still {doc.status}, please wait")
    if not doc.extracted_text:
        raise HTTPException(status_code=400, detail="No text available for this document")

    answer = ai_service.answer_question(doc.extracted_text, request.question)
    return {
        "document_id": document_id,
        "question": request.question,
        "answer": answer
    }