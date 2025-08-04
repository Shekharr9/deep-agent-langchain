"""
Pydantic models for the FastAPI research service
"""
from typing import Dict, Optional
from pydantic import BaseModel


class ChatMessage(BaseModel):
    """Individual chat message"""
    role: str
    content: str


class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    message: str
    conversation_id: str = "default"
    max_results: int = 8
    search_depth: str = "advanced"


class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    response: str
    files: Dict[str, str] = {}
    conversation_id: str


class ConversationState(BaseModel):
    """Model for conversation state"""
    messages: list
    files: Dict[str, str] = {}


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    agent: str
    version: str = "1.0.0"


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
    detail: Optional[str] = None
    conversation_id: Optional[str] = None