"""
Debug script to test Tavily API connection
"""
import os
from dotenv import load_dotenv
from tavily import TavilyClient

# Load environment variables
load_dotenv()

def test_tavily_connection():
    """Test Tavily API connection"""
    print("🔍 Testing Tavily API Connection...")
    
    # Check if API key exists
    api_key = os.getenv("TAVILY_API_KEY")
    print(f"TAVILY_API_KEY found: {'Yes' if api_key else 'No'}")
    
    if api_key:
        print(f"API Key length: {len(api_key)} characters")
        print(f"API Key starts with: {api_key[:8]}..." if len(api_key) > 8 else f"API Key: {api_key}")
    else:
        print("❌ TAVILY_API_KEY not found in environment variables")
        return
    
    try:
        # Test Tavily client initialization
        print("\n🔧 Initializing Tavily client...")
        client = TavilyClient(api_key=api_key)
        print("✅ Tavily client initialized successfully")
        
        # Test a simple search
        print("\n🔍 Testing search...")
        result = client.search(
            query="renewable energy 2024",
            max_results=2,
            include_raw_content=False
        )
        
        print("✅ Search successful!")
        print(f"Number of results: {len(result.get('results', []))}")
        
        if result.get('results'):
            first_result = result['results'][0]
            print(f"First result title: {first_result.get('title', 'No title')}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print(f"Error type: {type(e)}")

if __name__ == "__main__":
    test_tavily_connection()