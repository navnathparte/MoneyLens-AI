from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.pdf_service import extract_text_from_pdf
from app.services.document_service import classify_document

router = APIRouter(prefix="/api/v1/documents", tags=["Documents"])


class ProcessDocumentRequest(BaseModel):
    file_path: str


@router.post("/process")
def process_document(request: ProcessDocumentRequest):

    extraction = extract_text_from_pdf(request.file_path)

    if not extraction["success"]:
        raise HTTPException(status_code=500, detail=extraction["message"])

    full_text = "\n".join(page["text"] for page in extraction["pages"])

    classification = classify_document(full_text)

    return {
        "success": True,
        "document_type": classification["document_type"],
        "confidence": classification["confidence"],
        "page_count": extraction["page_count"],
        "total_characters": extraction["total_characters"],
        "text": full_text,
    }
