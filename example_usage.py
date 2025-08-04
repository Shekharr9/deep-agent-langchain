"""
Example usage of the modular research system with Azure OpenAI
"""
import os
from dotenv import load_dotenv
from research_system.core import ResearchAgentFactory, get_gpt4o_model
from research_system.api import create_app
from pydantic import BaseModel
from typing import Optional

# Load environment variables from .env file
load_dotenv()


def setup_environment():
    """
    Setup environment variables for Azure OpenAI.
    You need to set these before running the examples.
    """
    required_env_vars = [
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_ENDPOINT", 
        "TAVILY_API_KEY"
    ]
    
    # Check for deployment name (either variable name works)
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    if not deployment:
        required_env_vars.append("AZURE_OPENAI_DEPLOYMENT_NAME")
    
    missing_vars = [var for var in required_env_vars if not os.getenv(var)]
    
    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease set these environment variables before running the examples.")
        return False
    
    print("✅ All required environment variables are set!")
    return True


def example_basic_research():
    """Example of basic research using default Azure OpenAI model"""
    print("\n🔍 Running Basic Research Example...")
    
    try:
        # Create research agent with default Azure OpenAI model
        agent = ResearchAgentFactory.create_basic_research_agent()
        
        # Research question
        question = "What are the latest developments in agentic ai in 2025?"
        
        print(f"Question: {question}")
        print("-" * 60)
        
        # Run research
        result = agent.invoke({
            "messages": [{"role": "user", "content": question}]
        })
        print(result)
        
        # Display results
        print("✅ Research completed!")
        files = result.get("files", {})
        print(f"Generated files: {list(files.keys())}")
        
        if "research_findings.md" in files:
            print("\n📊 Research Findings:")
            print("=" * 60)
            print(files["research_findings.md"][:1000] + "..." if len(files["research_findings.md"]) > 1000 else files["research_findings.md"])
            
    except Exception as e:
        print(f"❌ Error: {e}")


def example_custom_model_research():
    """Example using a specific GPT-4o model configuration"""
    print("\n🔍 Running Custom Model Research Example...")
    
    try:
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        custom_model = get_gpt4o_model(deployment)
        
        # Create agent with custom model
        agent = ResearchAgentFactory.create_basic_research_agent(
            model=custom_model,
            recursion_limit=50
        )
        
        question = "Compare the effectiveness of solar panels vs wind turbines for home energy generation"
        print(f"Question: {question}")
        print("-" * 60)
        
        result = agent.invoke({
            "messages": [{"role": "user", "content": question}]
        })
        
        print("✅ Custom model research completed!")
        files = result.get("files", {})
        print(f"Generated files: {list(files.keys())}")
        
    except Exception as e:
        print(f"❌ Error: {e}")


def example_structured_output():
    """Example of getting structured output from research"""
    print("\n📋 Running Structured Output Example...")
    
    try:
        from research_system.core import get_structured_output_model
        
        # Define structured output schema
        class ResearchSummary(BaseModel):
            """Research summary with key findings"""
            topic: str
            key_findings: list[str]
            confidence_score: float
            sources_count: int
            recommendation: Optional[str] = None
        
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        structured_model = get_structured_output_model(
            azure_deployment=deployment,
            schema_class=ResearchSummary
        )
        
        # Simple structured query (not using full research agent for this example)
        question = """Research electric vehicle adoption rates in 2024 and provide a structured summary with:
        - Topic description
        - 3-5 key findings
        - Confidence score (0-1)
        - Number of sources referenced
        - A recommendation"""
        
        print(f"Question: {question}")
        print("-" * 60)
        
        result = structured_model.invoke([{"role": "user", "content": question}])
        
        print("✅ Structured output received!")
        print(f"Type: {type(result)}")
        print(f"Result: {result}")
        
    except Exception as e:
        print(f"❌ Error: {e}")


def example_critique_agent():
    """Example using critique-only agent for quality assessment"""  
    print("\n🔍 Running Critique Agent Example...")
    
    try:
        # Create critique-focused agent
        critique_agent = ResearchAgentFactory.create_critique_only_agent()
        
        # Sample research to critique
        sample_research = """
        # Solar Energy Research Report
        
        Solar energy is good for the environment. Many people are installing solar panels.
        The cost has decreased. Solar panels work by converting sunlight to electricity.
        """
        
        critique_request = f"""Please critique this research report:
        
        {sample_research}
        
        Evaluate its quality, completeness, and identify areas for improvement."""
        
        print("Critiquing sample research...")
        print("-" * 60)
        
        result = critique_agent.invoke({
            "messages": [{"role": "user", "content": critique_request}]
        })
        
        print("✅ Critique completed!")
        if result.get("messages"):
            critique = result["messages"][-1].content
            print("\n📝 Critique:")
            print("=" * 60)
            print(critique)
            
    except Exception as e:
        print(f"❌ Error: {e}")


def main():
    """Run all examples"""
    print("🚀 Research System Examples with Azure OpenAI")
    print("=" * 60)
    
    if not setup_environment():
        return
    
    # Run examples
    example_basic_research()
    example_custom_model_research() 
    example_structured_output()
    example_critique_agent()
    
    print("\n✅ All examples completed!")
    print("\n💡 To run the API server:")
    print("   python main.py api")


if __name__ == "__main__":
    main()