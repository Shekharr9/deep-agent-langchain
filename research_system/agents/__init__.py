"""
Agents module for research system
"""
from .sub_agents import ALL_SUB_AGENTS, research_sub_agent, critique_sub_agent, fact_checker_sub_agent
from .prompts import RESEARCH_COORDINATOR_PROMPT

__all__ = [
    "ALL_SUB_AGENTS",
    "research_sub_agent", 
    "critique_sub_agent",
    "fact_checker_sub_agent",
    "RESEARCH_COORDINATOR_PROMPT"
]