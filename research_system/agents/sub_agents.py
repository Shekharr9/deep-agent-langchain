"""
Sub-agent configurations for the research system
"""
from .prompts import DEEP_RESEARCH_PROMPT, CRITIQUE_PROMPT, FACT_CHECKER_PROMPT

# Deep research sub-agent configuration
research_sub_agent = {
    "name": "deep-researcher",
    "description": "Expert researcher for conducting comprehensive, multi-angle research on specific topics. Excellent for diving deep into complex subjects. Use for focused research on individual topics or questions.",
    "prompt": DEEP_RESEARCH_PROMPT,
    "tools": ["tavily_search"]
}

# Critique sub-agent configuration
critique_sub_agent = {
    "name": "research-critic",
    "description": "Expert critic who evaluates research quality, identifies gaps, asks clarifying questions, and suggests improvements. Use after completing initial research to ensure quality and completeness.",
    "prompt": CRITIQUE_PROMPT,
    "tools": ["tavily_search"]
}

# Fact-checking sub-agent configuration
fact_checker_sub_agent = {
    "name": "fact-checker",
    "description": "Specialized agent for verifying facts, checking source reliability, and identifying claims that need stronger evidence. Use to ensure research accuracy.",
    "prompt": FACT_CHECKER_PROMPT,
    "tools": ["tavily_search"]
}

# List of all sub-agents
ALL_SUB_AGENTS = [
    research_sub_agent,
    critique_sub_agent,
    fact_checker_sub_agent
]