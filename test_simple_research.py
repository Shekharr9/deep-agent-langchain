"""
Simple test without using deepagents - just Azure OpenAI + Tavily search
"""
import os
from dotenv import load_dotenv
from research_system.core import get_gpt4o_model
from research_system.tools import tavily_search

# Load environment variables
load_dotenv()

def test_azure_openai():
    """Test Azure OpenAI directly"""
    print("🔍 Testing Azure OpenAI...")
    
    try:
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        model = get_gpt4o_model(deployment)
        
        response = model.invoke([
            {"role": "user", "content": "Hello! Can you confirm you're working? Just say 'Azure OpenAI is working!'"}
        ])
        
        print("✅ Azure OpenAI working!")
        print(f"Response: {response.content}")
        
    except Exception as e:
        print(f"❌ Azure OpenAI Error: {e}")

def test_tavily_search_function():
    """Test Tavily search function directly"""
    print("\n🔍 Testing Tavily search function...")
    
    try:
        result = tavily_search(
            query="renewable energy 2024",
            max_results=2
        )
        
        if "error" in result:
            print(f"❌ Tavily Search Error: {result['error']}")
        else:
            print("✅ Tavily search working!")
            print(f"Number of results: {len(result.get('results', []))}")
            
    except Exception as e:
        print(f"❌ Tavily Search Exception: {e}")

def test_combined():
    """Test Azure OpenAI with Tavily search results"""
    print("\n🔍 Testing combined Azure OpenAI + Tavily...")
    
    try:
        # Get search results
        search_results = tavily_search("renewable energy developments 2024", max_results=3)
        
        if "error" in search_results:
            print(f"❌ Search failed: {search_results['error']}")
            return
            
        # Use Azure OpenAI to summarize
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        model = get_gpt4o_model(deployment)
        
        prompt = f"""Based on these search results about renewable energy in 2024, provide a brief summary:

Search Results:
{search_results}

Please provide a 2-3 sentence summary of the key developments."""

        response = model.invoke([{"role": "user", "content": prompt}])
        
        print("✅ Combined test successful!")
        print(f"Summary: {response.content}")
        
    except Exception as e:
        print(f"❌ Combined test error: {e}")

if __name__ == "__main__":
    test_azure_openai()
    test_tavily_search_function() 
    test_combined()