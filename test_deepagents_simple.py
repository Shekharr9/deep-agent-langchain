"""
Test deepagents with a simple setup to isolate the issue
"""
import os
from dotenv import load_dotenv
from deepagents import create_deep_agent
from research_system.tools import tavily_search
from research_system.core import get_gpt4o_model

# Load environment variables
load_dotenv()

def test_simple_deepagent():
    """Test a simple deepagent without sub-agents"""
    print("🔍 Testing simple deepagent...")
    
    try:
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        model = get_gpt4o_model(deployment)
        
        # Create a very simple agent with just the search tool
        simple_instructions = """You are a helpful assistant. You have access to a web search tool called 'tavily_search'. 
        When the user asks a question, use the search tool to find relevant information and then provide a helpful response."""
        
        agent = create_deep_agent(
            tools=[tavily_search],
            instructions=simple_instructions,
            model=model,
            subagents=[]  # No sub-agents to simplify
        ).with_config({"recursion_limit": 100})
        
        print("✅ Simple agent created successfully")
        
        # Test with a simple question
        result = agent.invoke({
            "messages": [{"role": "user", "content": "What is renewable energy? Please search for current information."}]
        })
        
        print("✅ Simple agent executed successfully!")
        print(f"Response: {result['messages'][-1].content[:200]}...")
        
    except Exception as e:
        print(f"❌ Simple agent error: {e}")
        import traceback
        traceback.print_exc()

def test_tool_directly_in_deepagents():
    """Test if the tool works when called directly within deepagents context"""
    print("\n🔍 Testing tool execution in deepagents context...")
    
    try:
        from deepagents.tools import write_todos, write_file, read_file, ls, edit_file
        
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        model = get_gpt4o_model(deployment)
        
        # Test with built-in tools only first
        simple_instructions = """You are a helpful assistant. When asked about renewable energy, write the question to a file called 'question.txt' and then respond."""
        
        agent = create_deep_agent(
            tools=[write_file],  # Only built-in tools
            instructions=simple_instructions,
            model=model,
            subagents=[]
        ).with_config({"recursion_limit": 50})
        
        result = agent.invoke({
            "messages": [{"role": "user", "content": "What are the latest renewable energy developments?"}]
        })
        
        print("✅ Built-in tools working!")
        print(f"Files created: {list(result.get('files', {}).keys())}")
        
    except Exception as e:
        print(f"❌ Built-in tools error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_simple_deepagent()
    test_tool_directly_in_deepagents()