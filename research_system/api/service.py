"""
Service layer for research API
"""
import asyncio
from typing import Dict, Any
from concurrent.futures import ThreadPoolExecutor

from ..core import ResearchAgentFactory
from .models import ChatRequest, ChatResponse, ConversationState


class ResearchService:
    """Service class for handling research operations"""
    
    def __init__(self, max_workers: int = 4):
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
        self.conversations: Dict[str, ConversationState] = {}
        
        # Pre-create only the basic research agent
        self.basic_agent = ResearchAgentFactory.create_basic_research_agent()
    
    async def process_chat_request(self, request: ChatRequest) -> ChatResponse:
        """
        Process a chat request using the basic research agent
        
        Args:
            request: Chat request containing message and configuration
            
        Returns:
            ChatResponse with agent's response and generated files
        """
        # Run basic agent in thread pool to avoid blocking
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            self.executor,
            lambda: self.basic_agent.invoke({
                "messages": [{"role": "user", "content": request.message}]
            })
        )
        
        # Extract response and files
        response_content = self._extract_response(result)
        files = result.get("files", {})
        
        # Update conversation state
        self._update_conversation(request.conversation_id, result)
        
        return ChatResponse(
            response=response_content,
            files=files,
            conversation_id=request.conversation_id
        )
    
    def get_conversation(self, conversation_id: str) -> ConversationState:
        """Get conversation state by ID"""
        if conversation_id not in self.conversations:
            raise ValueError(f"Conversation {conversation_id} not found")
        return self.conversations[conversation_id]
    
    def get_conversation_files(self, conversation_id: str) -> Dict[str, str]:
        """Get files from a conversation"""
        conversation = self.get_conversation(conversation_id)
        return conversation.files
    
    def get_conversation_file(self, conversation_id: str, filename: str) -> str:
        """Get specific file content from a conversation"""
        files = self.get_conversation_files(conversation_id)
        if filename not in files:
            raise ValueError(f"File {filename} not found in conversation {conversation_id}")
        return files[filename]
    
    def delete_conversation(self, conversation_id: str) -> bool:
        """Delete a conversation"""
        if conversation_id not in self.conversations:
            return False
        del self.conversations[conversation_id]
        return True
    
    
    def _extract_response(self, result: Dict[str, Any]) -> str:
        """Extract response content from agent result"""
        messages = result.get("messages", [])
        if not messages:
            return "No response generated"
        
        last_message = messages[-1]
        if hasattr(last_message, 'content'):
            return last_message.content
        elif isinstance(last_message, dict):
            return last_message.get('content', 'No response content')
        else:
            return str(last_message)
    
    def _update_conversation(self, conversation_id: str, result: Dict[str, Any]):
        """Update conversation state with new result"""
        self.conversations[conversation_id] = ConversationState(
            messages=result.get("messages", []),
            files=result.get("files", {})
        )
    
    def cleanup(self):
        """Cleanup resources"""
        self.executor.shutdown(wait=True)