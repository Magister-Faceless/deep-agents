"""
Sonar Deep Research Agent with Human-in-the-Loop Approval

This module creates a deep agent configured with the Perplexity Sonar Deep Research tool
and proper human-in-the-loop approval for cost-sensitive operations.
"""

import os
from typing import Dict, Any, List
from deepagents import create_deep_agent
from langgraph.checkpoint.memory import InMemorySaver
from ..tools.perplexity_sonar_research import perplexity_sonar_deep_research

def create_sonar_research_agent(
    additional_tools: List = None,
    monthly_budget: float = 100.0,
    max_single_cost: float = 20.0,
    checkpointer = None
):
    """
    Create a deep agent with Sonar Deep Research capabilities and human-in-the-loop approval.
    
    Args:
        additional_tools: List of additional tools to include
        monthly_budget: Monthly budget limit for Sonar usage
        max_single_cost: Maximum cost per single query
        checkpointer: Custom checkpointer (defaults to InMemorySaver)
    
    Returns:
        Configured deep agent with Sonar research capabilities
    """
    
    # Set environment variables for thresholds if provided
    if monthly_budget != 100.0:
        os.environ["SONAR_MONTHLY_BUDGET"] = str(monthly_budget)
    if max_single_cost != 20.0:
        os.environ["SONAR_MAX_SINGLE_COST"] = str(max_single_cost)
    
    # Combine tools
    tools = [perplexity_sonar_deep_research]
    if additional_tools:
        tools.extend(additional_tools)
    
    # Create the agent with detailed instructions
    agent = create_deep_agent(
        tools=tools,
        instructions="""
        You are an expert research assistant with access to powerful research tools, including Perplexity Sonar Deep Research.

        ## Tool Usage Guidelines

        ### Perplexity Sonar Deep Research
        This is a premium tool for comprehensive research that:
        - Costs $5-20 per query
        - Takes 2-5 minutes to complete
        - Generates detailed reports (5000-15000 words)
        - Should only be used for complex research requiring expert analysis

        **When to use Sonar Deep Research:**
        - Academic research requiring literature reviews
        - Market analysis and competitive intelligence
        - Due diligence for business decisions
        - Complex technical analysis requiring expert insights
        - Policy analysis and regulatory framework research
        - Strategic planning requiring multiple authoritative sources

        **When NOT to use Sonar:**
        - Simple factual questions (use web search instead)
        - Current news or basic information
        - Casual queries that don't require deep analysis
        - Topics answerable with 3-5 regular search results

        ## Cost Management Protocol

        Before suggesting Sonar Deep Research:
        1. **Assess necessity**: Could regular web search suffice?
        2. **Estimate costs**: Inform user of expected cost ($5-20) and time (2-5 min)
        3. **Get approval**: Wait for explicit user consent for expensive queries
        4. **Choose effort level**: Use lowest level that meets requirements
           - Low effort: $5-8, basic research and overviews
           - Medium effort: $8-12, standard analysis (default)
           - High effort: $12-20, comprehensive reports (requires approval)

        ## Report Handling

        Sonar generates very long reports that will be:
        - Automatically saved to files for better viewing
        - Summarized in chat for quick overview
        - Available in full through the file system

        ## Human Approval Process

        For queries requiring approval:
        1. Explain why Sonar is needed vs alternatives
        2. Show estimated cost and time
        3. Wait for user approval before proceeding
        4. Provide cost-effective alternatives if declined

        Always prioritize cost-effective solutions while maintaining research quality.
        """,
        interrupt_config={
            # Configure human-in-the-loop for Sonar tool
            "perplexity_sonar_deep_research": {
                "allow_ignore": False,    # User cannot skip - must make a decision
                "allow_respond": True,    # User can provide additional context
                "allow_edit": True,       # User can modify query/parameters
                "allow_accept": True      # User can approve as-is
            }
        }
    )
    
    # Set up checkpointer for human-in-the-loop functionality
    if checkpointer is None:
        checkpointer = InMemorySaver()
    agent.checkpointer = checkpointer
    
    return agent

def create_research_workflow_example():
    """
    Example of how to use the Sonar research agent with human-in-the-loop approval.
    """
    
    # Create the agent
    agent = create_sonar_research_agent()
    
    # Example usage with approval workflow
    config = {"configurable": {"thread_id": "research_session_1"}}
    
    # The agent will analyze the query and suggest using Sonar if appropriate
    query = "Provide comprehensive analysis of quantum computing market opportunities and challenges through 2035"
    
    print("Starting research workflow...")
    
    # Stream the agent response
    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": query}]},
        config=config
    ):
        print(f"Agent: {chunk}")
        
        # If the agent suggests using Sonar, it will pause here for approval
        # The user can then:
        # 1. Accept: agent.stream(Command(resume=[{"type": "accept"}]), config=config)
        # 2. Edit: agent.stream(Command(resume=[{"type": "edit", "args": {...}}]), config=config)
        # 3. Respond: agent.stream(Command(resume=[{"type": "response", "args": "..."}]), config=config)

def handle_approval_response(agent, config: Dict[str, Any], approval_type: str, **kwargs):
    """
    Handle different types of approval responses.
    
    Args:
        agent: The configured agent
        config: Thread configuration
        approval_type: "accept", "edit", or "respond"
        **kwargs: Additional arguments based on approval type
    """
    from langgraph.prebuilt import Command
    
    if approval_type == "accept":
        # Proceed with the suggested Sonar query
        return agent.stream(Command(resume=[{"type": "accept"}]), config=config)
    
    elif approval_type == "edit":
        # Modify the query or parameters
        new_params = kwargs.get("params", {})
        return agent.stream(
            Command(resume=[{"type": "edit", "args": new_params}]), 
            config=config
        )
    
    elif approval_type == "respond":
        # Provide additional context or decline
        response = kwargs.get("response", "Please use a less expensive alternative.")
        return agent.stream(
            Command(resume=[{"type": "response", "args": response}]), 
            config=config
        )
    
    else:
        raise ValueError(f"Unknown approval type: {approval_type}")

# Example usage patterns
if __name__ == "__main__":
    # Create agent
    agent = create_sonar_research_agent()
    
    # Example 1: Simple query (should use regular tools)
    simple_query = "What is the current price of Bitcoin?"
    
    # Example 2: Complex query (should suggest Sonar)
    complex_query = """
    Conduct a comprehensive analysis of the global renewable energy transition, 
    including technological pathways, policy frameworks, economic implications, 
    and regional variations in implementation strategies through 2050.
    """
    
    print("Agent created successfully!")
    print("Ready for research queries with cost-aware human-in-the-loop approval.")
