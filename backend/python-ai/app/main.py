from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="MoneyLens AI", description="AI document processing service", version="1.0.0")


@app.get("/health")
def health():
    return {
        "success": True,
        "service": "moneylens-python-ai",
        "message": "MoneyLens AI Python service is running",
    }


@app.get("/api/v1/ai/status")
def ai_status():
    return {"success": True, "service": "python-ai", "status": "ready"}
