"""
Test the full research workflow step by step
"""
import os
from dotenv import load_dotenv
from research_system.core import ResearchAgentFactory

# Load environment variables
load_dotenv()

def test_basic_research_step_by_step():
    """Test basic research with detailed error tracking"""
    print("🔍 Testing Basic Research Workflow...")
    
    try:
        print("Step 1: Creating research agent...")
        agent = ResearchAgentFactory.create_basic_research_agent()
        print("✅ Research agent created successfully")
        
        print("Step 2: Preparing research question...")
        question = "What are renewable energy developments in 2024?"
        print(f"Question: {question}")
        
        print("Step 3: Invoking agent...")
        result = agent.invoke({
            "messages": [{"role": "user", "content": question}]
        })
        
        print("✅ Agent invocation successful!")
        print(f"Generated files: {list(result.get('files', {}).keys())}")
        
        # Check if there are any error messages
        messages = result.get("messages", [])
        for i, msg in enumerate(messages):
            if hasattr(msg, 'content') and 'error' in msg.content.lower():
                print(f"⚠️  Message {i} contains error: {msg.content[:200]}...")
                
        # Print final response
        if messages:
            final_msg = messages[-1]
            print(f"Final response: {final_msg.content[:300]}...")
            
    except Exception as e:
        print(f"❌ Basic research error: {e}")
        import traceback
        traceback.print_exc()

def test_critique_agent_step_by_step():
    """Test critique agent with detailed error tracking"""
    print("\n🔍 Testing Critique Agent Workflow...")
    
    try:
        print("Step 1: Creating critique agent...")
        agent = ResearchAgentFactory.create_critique_only_agent()
        print("✅ Critique agent created successfully")
        
        print("Step 2: Preparing critique request...")
        request = "Please provide a brief critique of renewable energy research quality standards."
        
        print("Step 3: Invoking critique agent...")
        result = agent.invoke({
            "messages": [{"role": "user", "content": request}]
        })
        
        print("✅ Critique agent invocation successful!")
        print(f"Generated files: {list(result.get('files', {}).keys())}")
        
        # Print final response
        messages = result.get("messages", [])
        if messages:
            final_msg = messages[-1]
            print(f"Critique response: {final_msg.content[:300]}...")
            
    except Exception as e:
        print(f"❌ Critique agent error: {e}")
        import traceback
        traceback.print_exc()

def test_subagents_individually():
    """Test each subagent type individually"""
    print("\n🔍 Testing Sub-agents Individually...")
    
    try:
        from research_system.agents import research_sub_agent, critique_sub_agent
        from research_system.core import get_gpt4o_model
        from research_system.tools import tavily_search
        from deepagents import create_deep_agent
        
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        model = get_gpt4o_model(deployment)
        
        print("Testing research sub-agent...")
        research_agent = create_deep_agent(
            tools=[tavily_search],
            instructions=research_sub_agent["prompt"],
            model=model,
            subagents=[]
        ).with_config({"recursion_limit": 50})
        
        result = research_agent.invoke({
            "messages": [{"role": "user", "content": "Research solar energy developments in 2024"}]
        })
        
        print("✅ Research sub-agent working!")
        print(f"Response length: {len(result['messages'][-1].content)} characters")
        
    except Exception as e:
        print(f"❌ Sub-agent test error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_basic_research_step_by_step()
    test_critique_agent_step_by_step()
    test_subagents_individually()