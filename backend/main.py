import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.config.settings import settings
from backend.agents.orchestrator import Orchestrator

app = FastAPI(
    title="FreelanceOS Backend",
    description="Agentic OS API to coordinate and automate freelance workflows.",
    version="1.0.0",
    debug=settings.DEBUG
)

# Set up CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Orchestrator
orchestrator = Orchestrator()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    status: str
    agent: str
    response: str

@app.get("/")
async def root():
    return {
        "message": "Welcome to FreelanceOS Backend API",
        "status": "healthy"
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = await orchestrator.process_command(request.message)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
