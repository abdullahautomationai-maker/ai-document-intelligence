from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import documents

app = FastAPI(title="AI Document Intelligence Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # React frontend will run on localhost:5173
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents.router, prefix="/documents", tags=["Documents"])

@app.get("/")
def home():
    return {"message": "AI Document Intelligence Platform is running!"}

@app.get("/health")
def health():
    return {"status": "ok"}