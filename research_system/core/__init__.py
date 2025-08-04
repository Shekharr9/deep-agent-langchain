"""
Core module for research system
"""
from .agent_factory import ResearchAgentFactory
from .models import (
    get_default_model,
    get_azure_openai_model,
    get_gpt4o_model,
    get_gpt35_turbo_model,
    get_structured_output_model
)

__all__ = [
    "ResearchAgentFactory",
    "get_default_model",
    "get_azure_openai_model", 
    "get_gpt4o_model",
    "get_gpt35_turbo_model",
    "get_structured_output_model"
]