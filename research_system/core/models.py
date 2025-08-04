"""
Model configurations for the research system
"""
import os
from dotenv import load_dotenv
from typing import Optional
from langchain_openai.chat_models.azure import AzureChatOpenAI
from langchain_core.language_models import LanguageModelLike

# Load environment variables from .env file
load_dotenv()


def get_azure_openai_model(
    azure_deployment: str,
    api_version: str = "2025-01-01-preview",
    temperature: float = 0.1,
    max_tokens: Optional[int] = None,
    azure_endpoint: Optional[str] = None,
    api_key: Optional[str] = None,
    model_name: Optional[str] = None,
) -> AzureChatOpenAI:
    """
    Create an Azure OpenAI model instance
    
    Args:
        azure_deployment: Azure deployment name
        api_version: Azure OpenAI API version
        temperature: Sampling temperature
        max_tokens: Maximum tokens to generate
        azure_endpoint: Azure endpoint URL (auto-inferred from env if not provided)
        api_key: Azure OpenAI API key (auto-inferred from env if not provided)
        model_name: Model name for tracing (e.g., 'gpt-4o', 'gpt-35-turbo')
    
    Returns:
        Configured AzureChatOpenAI instance
    
    Environment Variables:
        AZURE_OPENAI_API_KEY: Your Azure OpenAI API key
        AZURE_OPENAI_ENDPOINT: Your Azure OpenAI endpoint
    """
    return AzureChatOpenAI(
        azure_deployment=azure_deployment,
        api_version=api_version,
        temperature=temperature,
        max_tokens=max_tokens,
        azure_endpoint=azure_endpoint,
        api_key=api_key,
        model_name=model_name,
    )


def get_default_model() -> LanguageModelLike:
    """
    Get the default model for the research system.
    
    This function attempts to create an Azure OpenAI model using environment variables.
    You need to set the following environment variables:
    - AZURE_OPENAI_API_KEY
    - AZURE_OPENAI_ENDPOINT
    - AZURE_OPENAI_DEPLOYMENT (deployment name)
    
    Optionally:
    - AZURE_OPENAI_API_VERSION (defaults to "2024-05-01-preview")
    - AZURE_OPENAI_MODEL_NAME (for tracing, e.g., 'gpt-4o')
    
    Returns:
        Configured Azure OpenAI model
        
    Raises:
        ValueError: If required environment variables are not set
    """
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    if not deployment:
        raise ValueError(
            "AZURE_OPENAI_DEPLOYMENT or AZURE_OPENAI_DEPLOYMENT_NAME environment variable is required. "
            "Set it to your Azure OpenAI deployment name."
        )
    
    api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2025-01-01-preview")
    model_name = os.getenv("AZURE_OPENAI_MODEL_NAME")
    
    return get_azure_openai_model(
        azure_deployment=deployment,
        api_version=api_version,
        model_name=model_name,
        temperature=0.1,
        # max_tokens=50000,
    )


# Predefined model configurations
def get_gpt4o_model(azure_deployment: str) -> AzureChatOpenAI:
    """Get GPT-4o model configuration"""
    return get_azure_openai_model(
        azure_deployment=azure_deployment,
        model_name="gpt-4o",
        temperature=0.1,
        max_tokens=8000,
    )


def get_gpt35_turbo_model(azure_deployment: str) -> AzureChatOpenAI:
    """Get GPT-3.5 Turbo model configuration"""
    return get_azure_openai_model(
        azure_deployment=azure_deployment,
        model_name="gpt-35-turbo",
        temperature=0.1,
        max_tokens=4000,
    )


def get_structured_output_model(
    azure_deployment: str,
    schema_class,
    method: str = "json_schema",
    strict: bool = True
) -> AzureChatOpenAI:
    """
    Get model configured for structured output
    
    Args:
        azure_deployment: Azure deployment name
        schema_class: Pydantic model class for structured output
        method: Structured output method ('json_schema', 'function_calling', 'json_mode')
        strict: Whether to enforce strict schema compliance
    
    Returns:
        Model configured with structured output
    """
    model = get_azure_openai_model(
        azure_deployment=azure_deployment,
        model_name="gpt-4o",  # Structured output works best with GPT-4o
        temperature=0.0,  # Lower temperature for more consistent structured output
    )
    
    return model.with_structured_output(
        schema=schema_class,
        method=method,
        strict=strict
    )