"""
Modular Deep Research System

A comprehensive research system built on top of DeepAgents with:
- Web search capabilities using Tavily
- Specialized sub-agents for research, critique, and fact-checking  
- FastAPI web service for chat-based interaction
- Modular architecture for easy customization
"""
from .core import ResearchAgentFactory
from .api import create_app, ChatRequest, ChatResponse
from .tools import tavily_search
from .agents import ALL_SUB_AGENTS

__version__ = "1.0.0"

__all__ = [
    "ResearchAgentFactory",
    "create_app", 
    "ChatRequest",
    "ChatResponse",
    "tavily_search",
    "ALL_SUB_AGENTS"
]