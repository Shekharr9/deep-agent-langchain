"""
FastAPI endpoints for the research service
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .models import ChatRequest, ChatResponse, HealthResponse
from .service import ResearchService


# Global service instance
research_service = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan"""
    global research_service
    # Startup
    research_service = ResearchService()
    yield
    # Shutdown
    if research_service:
        research_service.cleanup()


def create_app() -> FastAPI:
    """Create and configure FastAPI application"""
    app = FastAPI(
        title="Deep Research Agent API",
        description="API for deep research with critique capabilities using sub-agents",
        version="1.0.0",
        lifespan=lifespan
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",  # React dev server
            "http://localhost:5173",  # Vite dev server  
            "http://localhost:8080",  # Alternative dev server
            "http://127.0.0.1:3000",
            "http://127.0.0.1:5173", 
            "http://127.0.0.1:8080",
        ],
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        allow_headers=["*"],
    )
    
    @app.get("/", response_model=HealthResponse)
    async def root():
        """Root endpoint"""
        return HealthResponse(
            status="running",
            agent="ready",
            version="1.0.0"
        )
    
    @app.post("/chat", response_model=ChatResponse)
    async def chat_endpoint(request: ChatRequest):
        """
        Chat endpoint for research queries with critique capabilities
        
        - **message**: The research question or task
        - **conversation_id**: Unique identifier for the conversation
        - **max_results**: Maximum search results to return
        - **search_depth**: Search depth (basic/advanced)
        """
        try:
            return await research_service.process_chat_request(request)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Research failed: {str(e)}")
    
    @app.get("/conversation/{conversation_id}")
    async def get_conversation(conversation_id: str):
        """Get conversation history and files"""
        try:
            conversation = research_service.get_conversation(conversation_id)
            return conversation.dict()
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))
    
    @app.get("/conversation/{conversation_id}/files")
    async def get_files(conversation_id: str):
        """Get generated files from conversation"""
        try:
            files = research_service.get_conversation_files(conversation_id)
            return {"files": files}
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))
    
    @app.get("/conversation/{conversation_id}/files/{filename}")
    async def get_file(conversation_id: str, filename: str):
        """Get specific file content"""
        try:
            content = research_service.get_conversation_file(conversation_id, filename)
            return {"filename": filename, "content": content}
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))
    
    @app.delete("/conversation/{conversation_id}")
    async def delete_conversation(conversation_id: str):
        """Delete conversation history"""
        success = research_service.delete_conversation(conversation_id)
        if not success:
            raise HTTPException(status_code=404, detail="Conversation not found")
        return {"message": "Conversation deleted"}
    
    @app.get("/health", response_model=HealthResponse)
    async def health_check():
        """Health check endpoint"""
        return HealthResponse(
            status="healthy",
            agent="ready",
            version="1.0.0"
        )
    
    return app