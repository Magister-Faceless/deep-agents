import os
import requests
import time
import asyncio
import json
from typing import Optional, Literal, Dict, Any
from langchain_core.tools import tool

# Pricing information (per 1M tokens/requests)
PRICING = {
    "input_tokens": 2.0,      # $2 per 1M tokens
    "output_tokens": 8.0,     # $8 per 1M tokens
    "citation_tokens": 2.0,   # $2 per 1M tokens
    "reasoning_tokens": 3.0,  # $3 per 1M tokens
    "search_queries": 5.0     # $5 per 1K requests
}

# Usage thresholds
THRESHOLDS = {
    "max_monthly_cost": 100.0,  # $100 monthly limit
    "max_single_query_cost": 20.0,  # $20 per query limit
    "min_query_length": 50,  # Minimum characters for meaningful research
    "max_query_length": 2000  # Maximum characters to avoid excessive costs
}

@tool
def perplexity_sonar_deep_research(
    query: str,
    reasoning_effort: Literal["low", "medium", "high"] = "medium",
    use_async: bool = True,
    max_cost_override: bool = False
) -> Dict[str, Any]:
    """
    Perform deep research using Perplexity Sonar Deep Research model.

    This tool conducts exhaustive searches across hundreds of sources, synthesizes expert-level
    insights, and generates detailed reports. It should only be used for complex research questions
    requiring comprehensive analysis, not for casual queries.

    IMPORTANT: This tool incurs significant API costs ($5-20 per query) and may take 2-5 minutes 
    to complete. The results will be saved to a file for easy viewing due to their length.

    Args:
        query: The research question (50-2000 characters recommended)
        reasoning_effort: Level of analysis depth ("low", "medium", "high")
        use_async: Whether to use async API (recommended for long queries)
        max_cost_override: Set to True only if you have explicit approval to exceed normal cost limits

    Returns:
        Dictionary containing research results, analysis, citations, and usage information

    Usage Guidelines:
    - Use for: Academic research, market analysis, due diligence, complex technical analysis
    - Avoid for: Simple factual questions, current news, basic web searches
    - Cost: Typically $5-20 per query depending on complexity
    - Time: 2-5 minutes for completion
    - Output: Results saved to file due to length (typically 5000-15000 words)
    """

    # Input validation
    if not query or len(query.strip()) < THRESHOLDS["min_query_length"]:
        return {
            "error": f"Query too short. Minimum {THRESHOLDS['min_query_length']} characters required for meaningful research.",
            "usage_info": {"estimated_cost": 0, "estimated_time": 0}
        }

    if len(query) > THRESHOLDS["max_query_length"]:
        return {
            "error": f"Query too long. Maximum {THRESHOLDS['max_query_length']} characters allowed to manage costs.",
            "usage_info": {"estimated_cost": 0, "estimated_time": 0}
        }

    # Estimate costs and time
    estimated_cost, estimated_time = estimate_usage(query, reasoning_effort)

    if reasoning_effort == "high" and not max_cost_override:
        return {
            "error": "High reasoning effort requires explicit cost override approval due to increased costs.",
            "usage_info": {"estimated_cost": estimated_cost, "estimated_time": estimated_time},
            "approval_required": True,
            "suggested_params": {
                "query": query,
                "reasoning_effort": reasoning_effort,
                "use_async": use_async,
                "max_cost_override": True
            }
        }

    if estimated_cost > THRESHOLDS["max_single_query_cost"] and not max_cost_override:
        return {
            "error": f"Estimated cost ${estimated_cost:.2f} exceeds limit of ${THRESHOLDS['max_single_query_cost']}. Requires approval.",
            "usage_info": {"estimated_cost": estimated_cost, "estimated_time": estimated_time},
            "approval_required": True,
            "suggested_params": {
                "query": query,
                "reasoning_effort": reasoning_effort,
                "use_async": use_async,
                "max_cost_override": True
            }
        }

    # Check monthly budget
    current_monthly_usage = get_monthly_usage()
    if current_monthly_usage + estimated_cost > THRESHOLDS["max_monthly_cost"]:
        return {
            "error": f"Monthly budget limit would be exceeded. Current: ${current_monthly_usage:.2f}, Estimated: ${estimated_cost:.2f}, Limit: ${THRESHOLDS['max_monthly_cost']}",
            "usage_info": {"estimated_cost": estimated_cost, "estimated_time": estimated_time}
        }

    # Get API key
    api_key = os.environ.get("PERPLEXITY_API_KEY")
    if not api_key:
        return {
            "error": "PERPLEXITY_API_KEY environment variable is required",
            "usage_info": {"estimated_cost": 0, "estimated_time": 0}
        }

    try:
        if use_async:
            result = execute_async_research(api_key, query, reasoning_effort, estimated_cost, estimated_time)
        else:
            result = execute_sync_research(api_key, query, reasoning_effort, estimated_cost, estimated_time)
        
        # Save the research report to a file for better viewing
        if "research_results" in result and "choices" in result["research_results"]:
            report_content = result["research_results"]["choices"][0]["message"]["content"]
            filename = save_research_report(query, report_content, result["usage_info"])
            result["report_file"] = filename
            result["summary"] = create_report_summary(report_content)
        
        return result

    except Exception as e:
        return {
            "error": f"Research execution failed: {str(e)}",
            "usage_info": {"estimated_cost": estimated_cost, "estimated_time": estimated_time}
        }

def execute_sync_research(api_key: str, query: str, reasoning_effort: str, estimated_cost: float, estimated_time: int) -> Dict[str, Any]:
    """Execute synchronous research request"""
    start_time = time.time()

    url = "https://api.perplexity.ai/chat/completions"
    payload = {
        "model": "sonar-deep-research",
        "messages": [
            {
                "role": "user",
                "content": f"Conduct comprehensive research on: {query}. Provide expert-level analysis with citations from multiple authoritative sources. Structure the response as a detailed report with clear sections and subsections."
            }
        ],
        "reasoning_effort": reasoning_effort
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()

    actual_time = time.time() - start_time
    result = response.json()

    # Calculate actual usage and costs
    usage_info = calculate_actual_usage(result, estimated_cost, estimated_time, actual_time)

    return {
        "research_results": result,
        "usage_info": usage_info,
        "metadata": {
            "query_length": len(query),
            "reasoning_effort": reasoning_effort,
            "execution_time": actual_time,
            "timestamp": time.time(),
            "method": "synchronous"
        }
    }

def execute_async_research(api_key: str, query: str, reasoning_effort: str, estimated_cost: float, estimated_time: int) -> Dict[str, Any]:
    """Execute asynchronous research request"""
    start_time = time.time()

    # Submit async request
    submit_url = "https://api.perplexity.ai/async/chat/completions"
    payload = {
        "request": {
            "model": "sonar-deep-research",
            "messages": [
                {
                    "role": "user",
                    "content": f"Conduct comprehensive research on: {query}. Provide expert-level analysis with citations from multiple authoritative sources. Structure the response as a detailed report with clear sections and subsections."
                }
            ],
            "reasoning_effort": reasoning_effort
        }
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # Submit the request
    submit_response = requests.post(submit_url, json=payload, headers=headers)
    submit_response.raise_for_status()
    submit_result = submit_response.json()
    
    request_id = submit_result["id"]
    
    # Poll for completion
    retrieve_url = f"https://api.perplexity.ai/async/chat/completions/{request_id}"
    retrieve_headers = {"Authorization": f"Bearer {api_key}"}
    
    max_wait_time = 600  # 10 minutes max
    poll_interval = 10   # Check every 10 seconds
    elapsed_time = 0
    
    while elapsed_time < max_wait_time:
        time.sleep(poll_interval)
        elapsed_time += poll_interval
        
        retrieve_response = requests.get(retrieve_url, headers=retrieve_headers)
        retrieve_response.raise_for_status()
        result = retrieve_response.json()
        
        if result["status"] == "COMPLETED":
            actual_time = time.time() - start_time
            usage_info = calculate_actual_usage(result["response"], estimated_cost, estimated_time, actual_time)
            
            return {
                "research_results": result["response"],
                "usage_info": usage_info,
                "metadata": {
                    "query_length": len(query),
                    "reasoning_effort": reasoning_effort,
                    "execution_time": actual_time,
                    "timestamp": time.time(),
                    "method": "asynchronous",
                    "request_id": request_id
                }
            }
        elif result["status"] == "FAILED":
            raise Exception(f"Async request failed: {result.get('error_message', 'Unknown error')}")
    
    raise Exception(f"Async request timed out after {max_wait_time} seconds")

def save_research_report(query: str, content: str, usage_info: Dict[str, Any]) -> Dict[str, Any]:
    """Save research report to a file and return file info"""
    # Create a safe filename from the query
    safe_query = "".join(c for c in query[:50] if c.isalnum() or c in (' ', '-', '_')).rstrip()
    timestamp = int(time.time())
    filename = f"sonar_research_{safe_query.replace(' ', '_')}_{timestamp}.md"
    
    # Create the report content with metadata
    report_header = f"""# Sonar Deep Research Report

**Query:** {query}
**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Cost:** ${usage_info.get('actual_cost', 0):.2f}
**Execution Time:** {usage_info.get('actual_time', 0):.1f} seconds
**Tokens Used:** {usage_info.get('tokens_used', {}).get('completion', 0):,}

---

"""
    
    full_content = report_header + content
    
    return {
        "filename": filename,
        "content": full_content,
        "metadata": {
            "query": query,
            "timestamp": timestamp,
            "usage_info": usage_info
        }
    }

def create_report_summary(content: str) -> str:
    """Create a brief summary of the research report"""
    # Extract first few paragraphs or up to 500 characters
    lines = content.split('\n')
    summary_lines = []
    char_count = 0
    
    for line in lines:
        if line.strip() and not line.startswith('#'):
            summary_lines.append(line.strip())
            char_count += len(line)
            if char_count > 500 or len(summary_lines) >= 3:
                break
    
    summary = ' '.join(summary_lines)
    if len(summary) > 500:
        summary = summary[:497] + "..."
    
    return summary

def estimate_usage(query: str, reasoning_effort: str) -> tuple[float, int]:
    """Estimate cost and time for a Sonar query"""
    # Base estimates
    base_input_tokens = len(query.split()) * 1.3  # Rough token estimation
    base_output_tokens = 4000 if reasoning_effort == "low" else 6000 if reasoning_effort == "medium" else 8000
    base_search_queries = 8 if reasoning_effort == "low" else 12 if reasoning_effort == "medium" else 16
    base_reasoning_tokens = 30000 if reasoning_effort == "low" else 50000 if reasoning_effort == "medium" else 70000

    # Calculate costs
    input_cost = (base_input_tokens / 1000000) * PRICING["input_tokens"]
    output_cost = (base_output_tokens / 1000000) * PRICING["output_tokens"]
    search_cost = (base_search_queries / 1000) * PRICING["search_queries"]
    reasoning_cost = (base_reasoning_tokens / 1000000) * PRICING["reasoning_tokens"]

    total_cost = input_cost + output_cost + search_cost + reasoning_cost

    # Time estimation (rough)
    base_time = 120  # 2 minutes base
    time_multiplier = 1.5 if reasoning_effort == "medium" else 2.0 if reasoning_effort == "high" else 1.0
    estimated_time = int(base_time * time_multiplier)

    return total_cost, estimated_time

def calculate_actual_usage(result: dict, estimated_cost: float, estimated_time: int, actual_time: float) -> dict:
    """Calculate actual usage from API response"""
    usage = result.get("usage", {})

    actual_cost = (
        (usage.get("prompt_tokens", 0) / 1000000) * PRICING["input_tokens"] +
        (usage.get("completion_tokens", 0) / 1000000) * PRICING["output_tokens"] +
        (usage.get("citation_tokens", 0) / 1000000) * PRICING["citation_tokens"] +
        (usage.get("reasoning_tokens", 0) / 1000000) * PRICING["reasoning_tokens"] +
        (usage.get("num_search_queries", 0) / 1000) * PRICING["search_queries"]
    )

    return {
        "estimated_cost": estimated_cost,
        "actual_cost": actual_cost,
        "cost_accuracy": abs(actual_cost - estimated_cost) / estimated_cost if estimated_cost > 0 else 0,
        "estimated_time": estimated_time,
        "actual_time": actual_time,
        "time_accuracy": abs(actual_time - estimated_time) / estimated_time if estimated_time > 0 else 0,
        "tokens_used": {
            "prompt": usage.get("prompt_tokens", 0),
            "completion": usage.get("completion_tokens", 0),
            "citation": usage.get("citation_tokens", 0),
            "reasoning": usage.get("reasoning_tokens", 0)
        },
        "search_queries": usage.get("num_search_queries", 0)
    }

def get_monthly_usage() -> float:
    """Get current monthly usage (implement with persistent storage)"""
    # This would typically read from a database or file
    # For now, return 0 - implement proper tracking in production
    return 0.0
