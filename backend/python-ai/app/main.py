from fastapi import FastAPI
from dotenv import load_dotenv

from app.api.document import router as document_router

load_dotenv()

app = FastAPI(title="MoneyLens AI", description="AI document processing service", version="1.0.0")


@app.get("/health")
def health():
    return {
        "success": True,
        "service": "moneylens-python-ai",
        "message": "MoneyLens AI Python service is running",
    }


app.include_router(document_router)


@app.get("/api/v1/ai/status")
def ai_status():
    return {"success": True, "service": "python-ai", "status": "ready"}
