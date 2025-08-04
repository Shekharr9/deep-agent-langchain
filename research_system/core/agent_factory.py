"""
Factory for creating research agents
"""
from typing import Optional, List
from deepagents import create_deep_agent, SubAgent
from langchain_core.language_models import LanguageModelLike

from ..tools import tavily_search
from ..agents import ALL_SUB_AGENTS, RESEARCH_COORDINATOR_PROMPT
from .models import get_default_model


class ResearchAgentFactory:
    """Factory class for creating research agents with different configurations"""
    
    @staticmethod
    def create_basic_research_agent(
        model: Optional[LanguageModelLike] = None,
        recursion_limit: int = 50
    ):
        """
        Create a basic research agent with default sub-agents
        
        Args:
            model: Language model to use (defaults to claude-sonnet-4)
            recursion_limit: Maximum recursion limit for the agent
            
        Returns:
            Configured research agent
        """
        if model is None:
            model = get_default_model()
            
        agent = create_deep_agent(
            tools=[tavily_search],
            instructions=RESEARCH_COORDINATOR_PROMPT,
            subagents=ALL_SUB_AGENTS,
            model=model
        )
        return agent.with_config({"recursion_limit": recursion_limit})
    
    @staticmethod
    def create_custom_research_agent(
        custom_subagents: List[SubAgent] = None,
        custom_instructions: str = None,
        model: Optional[LanguageModelLike] = None,
        recursion_limit: int = 50
    ):
        """
        Create a custom research agent with specified sub-agents and instructions
        
        Args:
            custom_subagents: List of custom sub-agents to use
            custom_instructions: Custom instructions for the main agent
            model: Language model to use
            recursion_limit: Maximum recursion limit for the agent
            
        Returns:
            Configured custom research agent
        """
        if model is None:
            model = get_default_model()
            
        subagents = custom_subagents or ALL_SUB_AGENTS
        instructions = custom_instructions or RESEARCH_COORDINATOR_PROMPT
        
        agent = create_deep_agent(
            tools=[tavily_search],
            instructions=instructions,
            subagents=subagents,
            model=model
        )
        return agent.with_config({"recursion_limit": recursion_limit})
    
    @staticmethod
    def create_critique_only_agent(
        model: Optional[LanguageModelLike] = None,
        recursion_limit: int = 50
    ):
        """
        Create an agent focused only on critique and quality assessment
        
        Args:
            model: Language model to use
            recursion_limit: Maximum recursion limit for the agent
            
        Returns:
            Configured critique-focused agent
        """
        from ..agents.sub_agents import critique_sub_agent, fact_checker_sub_agent
        
        if model is None:
            model = get_default_model()
            
        critique_instructions = """You are a research quality specialist focused on evaluation and improvement.
        
Your role is to:
1. Evaluate research quality and completeness
2. Identify gaps and areas for improvement  
3. Ask clarifying questions
4. Verify facts and sources
5. Provide actionable feedback

Use your specialized sub-agents to conduct thorough quality assessments."""
        
        agent = create_deep_agent(
            tools=[tavily_search],
            instructions=critique_instructions,
            subagents=[critique_sub_agent, fact_checker_sub_agent],
            model=model
        )
        return agent.with_config({"recursion_limit": recursion_limit})