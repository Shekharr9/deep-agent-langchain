# Modular Deep Research System

A comprehensive research system built on top of DeepAgents with web search capabilities, specialized sub-agents, and FastAPI web service for chat-based interaction.

## Features

- **Deep Research**: Multi-angle research with fact verification and synthesis
- **Critique System**: Quality evaluation with clarifying questions
- **Fact Checking**: Source verification and claim validation  
- **Web Search**: Powered by Tavily API for comprehensive search
- **Modular Architecture**: Easy to customize and extend
- **FastAPI Service**: RESTful API for chat-based interaction

## Project Structure

```
research_system/
├── tools/
│   ├── __init__.py
│   └── search.py          # Tavily search integration
├── agents/
│   ├── __init__.py
│   ├── prompts.py         # Agent prompts
│   └── sub_agents.py      # Sub-agent configurations
├── core/
│   ├── __init__.py
│   └── agent_factory.py   # Agent creation factory
└── api/
    ├── __init__.py
    ├── endpoints.py       # FastAPI routes
    ├── models.py          # Pydantic models
    └── service.py         # Business logic
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your actual values
# Required variables:
export AZURE_OPENAI_API_KEY="your_azure_openai_api_key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT="your_deployment_name"
export TAVILY_API_KEY="your_tavily_api_key"

# Optional:
export AZURE_OPENAI_API_VERSION="2024-05-01-preview"  # Default if not set
export AZURE_OPENAI_MODEL_NAME="gpt-4o"  # For tracking/tracing
```

## Usage

### Command Line Interface

Run the research example:
```bash
python main.py example
```

Start the API server:
```bash
python main.py api
```

### Programmatic Usage

```python
from research_system.core import ResearchAgentFactory, get_gpt4o_model

# Create basic research agent (uses default Azure OpenAI model)
agent = ResearchAgentFactory.create_basic_research_agent()

# Or create with specific model
custom_model = get_gpt4o_model("your-deployment-name")
agent = ResearchAgentFactory.create_basic_research_agent(model=custom_model)

# Run research
result = agent.invoke({
    "messages": [{"role": "user", "content": "Your research question"}]
})

# Access results
print(result["messages"][-1].content)
print(result.get("files", {}))
```

### API Usage

Start the server:
```bash
python main.py api
```

Send research requests:
```bash
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{
       "message": "What are the latest AI developments?",
       "conversation_id": "research_001",
       "agent_type": "basic"
     }'
```

## Agent Types

- **basic**: Full research agent with all sub-agents
- **critique_only**: Focused on quality evaluation and fact-checking
- **custom**: Customizable agent configuration

## Sub-Agents

1. **deep-researcher**: Comprehensive multi-angle research
2. **research-critic**: Quality evaluation and gap identification  
3. **fact-checker**: Source verification and claim validation

## API Endpoints

- `POST /chat` - Submit research questions
- `GET /conversation/{id}` - Get conversation history
- `GET /conversation/{id}/files` - Get generated files
- `GET /conversation/{id}/files/{filename}` - Get specific file
- `DELETE /conversation/{id}` - Delete conversation
- `GET /health` - Health check

## Environment Variables

### Required
- `AZURE_OPENAI_API_KEY` - Your Azure OpenAI API key
- `AZURE_OPENAI_ENDPOINT` - Your Azure OpenAI endpoint URL
- `AZURE_OPENAI_DEPLOYMENT` - Your Azure OpenAI deployment name
- `TAVILY_API_KEY` - Required for web search

### Optional
- `AZURE_OPENAI_API_VERSION` - API version (default: "2024-05-01-preview")
- `AZURE_OPENAI_MODEL_NAME` - Model name for tracing (e.g., "gpt-4o")

## Customization

### Adding Custom Tools

```python
from research_system.tools import tavily_search

def custom_tool(query: str):
    """Your custom tool implementation"""
    return {"result": "custom data"}

# Use in agent factory
agent = create_deep_agent(
    tools=[tavily_search, custom_tool],
    instructions="Your custom instructions",
    subagents=ALL_SUB_AGENTS
)
```

### Custom Sub-Agents

```python
custom_subagent = {
    "name": "specialist",
    "description": "Specialized analysis agent",
    "prompt": "Your specialized prompt",
    "tools": ["tavily_search"]
}

agent = ResearchAgentFactory.create_custom_research_agent(
    custom_subagents=[custom_subagent]
)
```

## License

MIT License