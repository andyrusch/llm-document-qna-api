# app/routes/qna.py

from fastapi import APIRouter, UploadFile, Form
from app.services.document_processor import process_document, answer_question

router = APIRouter(prefix="/qna", tags=["Document Q&A"])

@router.post("/ask")
async def ask_question(file: UploadFile, question: str = Form(...)):
    """
    Upload a document and ask a question about it.
    """
    content = await file.read()
    docs = process_document(content)
    answer = answer_question(docs, question)
    return {"answer": answer}
