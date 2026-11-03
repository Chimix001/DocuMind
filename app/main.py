from fastapi import FastAPI

from app.api import upload, chat, documents



app = FastAPI(
    title="AI Document Chat API",
    description="Upload documents and chat with their content.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Document Chat API",
        "status": "running"
    }
app.include_router(upload.router, prefix="/api", tags=["Upload"])
app.include_router(chat.router, prefix="/api", tags=["Chat"])
app.include_router(documents.router, prefix="/api", tags=["Documents"])