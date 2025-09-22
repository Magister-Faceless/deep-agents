"""
File Integration for Sonar Deep Research Reports

This module handles the integration between Sonar research reports and the deepagents
virtual file system, ensuring long reports are properly saved and accessible through
the UI.
"""

import time
import json
from typing import Dict, Any, Optional

def save_sonar_report_to_files(
    query: str, 
    content: str, 
    usage_info: Dict[str, Any],
    files_state: Dict[str, str]
) -> Dict[str, str]:
    """
    Save Sonar research report to the deepagents virtual file system.
    
    Args:
        query: The original research query
        content: The full research report content
        usage_info: Usage and cost information
        files_state: Current files state from the agent
    
    Returns:
        Updated files state with the new report
    """
    
    # Create a safe filename from the query
    safe_query = "".join(c for c in query[:50] if c.isalnum() or c in (' ', '-', '_')).rstrip()
    timestamp = int(time.time())
    filename = f"sonar_research_{safe_query.replace(' ', '_')}_{timestamp}.md"
    
    # Create the report content with metadata header
    report_header = f"""# Sonar Deep Research Report

**Query:** {query}
**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Cost:** ${usage_info.get('actual_cost', 0):.2f}
**Execution Time:** {usage_info.get('actual_time', 0):.1f} seconds
**Tokens Used:** {usage_info.get('tokens_used', {}).get('completion', 0):,}
**Search Queries:** {usage_info.get('search_queries', 0)}

---

"""
    
    full_content = report_header + content
    
    # Update the files state
    updated_files = files_state.copy()
    updated_files[filename] = full_content
    
    # Also create a summary file for quick reference
    summary_filename = f"sonar_summary_{safe_query.replace(' ', '_')}_{timestamp}.md"
    summary_content = create_report_summary_file(query, content, usage_info, filename)
    updated_files[summary_filename] = summary_content
    
    return updated_files

def create_report_summary_file(
    query: str, 
    content: str, 
    usage_info: Dict[str, Any], 
    full_report_filename: str
) -> str:
    """
    Create a summary file for the research report.
    
    Args:
        query: The original research query
        content: The full research report content
        usage_info: Usage and cost information
        full_report_filename: Name of the full report file
    
    Returns:
        Summary file content
    """
    
    # Extract key sections or first few paragraphs
    lines = content.split('\n')
    summary_lines = []
    char_count = 0
    section_count = 0
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Include headers and first few content paragraphs
        if line.startswith('#') or (not line.startswith('#') and section_count < 3):
            summary_lines.append(line)
            char_count += len(line)
            
            if not line.startswith('#'):
                section_count += 1
                
            if char_count > 1000:
                break
    
    summary_text = '\n\n'.join(summary_lines)
    if char_count > 1000:
        summary_text += "\n\n*[Report continues in full version...]*"
    
    summary_content = f"""# Research Summary

**Query:** {query}
**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Full Report:** {full_report_filename}
**Cost:** ${usage_info.get('actual_cost', 0):.2f}
**Word Count:** ~{len(content.split())} words

## Executive Summary

{summary_text}

---

**Note:** This is a summary. View the full report in `{full_report_filename}` for complete analysis with citations and detailed findings.
"""
    
    return summary_content

def create_sonar_metadata_file(
    query: str,
    usage_info: Dict[str, Any],
    metadata: Dict[str, Any],
    files_state: Dict[str, str]
) -> Dict[str, str]:
    """
    Create a metadata file with usage statistics and information.
    
    Args:
        query: The original research query
        usage_info: Usage and cost information
        metadata: Additional metadata from the research
        files_state: Current files state
    
    Returns:
        Updated files state with metadata file
    """
    
    timestamp = int(time.time())
    metadata_filename = f"sonar_metadata_{timestamp}.json"
    
    metadata_content = {
        "query": query,
        "timestamp": timestamp,
        "generated_at": time.strftime('%Y-%m-%d %H:%M:%S'),
        "usage_info": usage_info,
        "metadata": metadata,
        "cost_breakdown": {
            "input_tokens_cost": (usage_info.get('tokens_used', {}).get('prompt', 0) / 1000000) * 2.0,
            "output_tokens_cost": (usage_info.get('tokens_used', {}).get('completion', 0) / 1000000) * 8.0,
            "citation_tokens_cost": (usage_info.get('tokens_used', {}).get('citation', 0) / 1000000) * 2.0,
            "reasoning_tokens_cost": (usage_info.get('tokens_used', {}).get('reasoning', 0) / 1000000) * 3.0,
            "search_queries_cost": (usage_info.get('search_queries', 0) / 1000) * 5.0
        }
    }
    
    updated_files = files_state.copy()
    updated_files[metadata_filename] = json.dumps(metadata_content, indent=2)
    
    return updated_files

def format_sonar_chat_response(
    query: str,
    usage_info: Dict[str, Any],
    report_filename: str,
    summary_filename: str,
    summary_text: str
) -> str:
    """
    Format a concise chat response for Sonar research completion.
    
    Args:
        query: The original research query
        usage_info: Usage and cost information
        report_filename: Name of the full report file
        summary_filename: Name of the summary file
        summary_text: Brief summary text
    
    Returns:
        Formatted chat response
    """
    
    response = f"""## ✅ Sonar Deep Research Completed

**Query:** {query}

**📊 Usage Summary:**
- **Cost:** ${usage_info.get('actual_cost', 0):.2f}
- **Time:** {usage_info.get('actual_time', 0):.1f} seconds
- **Words Generated:** ~{usage_info.get('tokens_used', {}).get('completion', 0) * 0.75:,.0f}
- **Sources Searched:** {usage_info.get('search_queries', 0)} queries

**📄 Files Created:**
- **Full Report:** `{report_filename}` (Complete analysis with citations)
- **Summary:** `{summary_filename}` (Executive overview)

**🔍 Key Findings Preview:**
{summary_text[:300]}{"..." if len(summary_text) > 300 else ""}

The complete research report has been saved to your files. You can view the full analysis by clicking on `{report_filename}` in the files panel, or review the executive summary in `{summary_filename}`.

*Note: Due to the comprehensive nature of Sonar research (typically 5,000-15,000 words), the full report is saved as a file for better readability.*"""

    return response

def extract_citations_summary(content: str) -> str:
    """
    Extract and summarize citations from the research report.
    
    Args:
        content: The full research report content
    
    Returns:
        Summary of citations and sources
    """
    
    # Look for citation patterns like [1], [2], etc.
    import re
    citations = re.findall(r'\[(\d+)\]', content)
    unique_citations = list(set(citations))
    
    if unique_citations:
        citation_count = len(unique_citations)
        return f"Research includes {citation_count} authoritative sources with detailed citations."
    else:
        return "Research includes multiple authoritative sources."

# Integration helper functions for the main tool
def integrate_with_deepagents_files(
    research_result: Dict[str, Any],
    current_files: Dict[str, str]
) -> tuple[Dict[str, str], str]:
    """
    Main integration function to handle Sonar results with deepagents file system.
    
    Args:
        research_result: Complete result from Sonar research
        current_files: Current state of the virtual file system
    
    Returns:
        Tuple of (updated_files_state, chat_response)
    """
    
    if "research_results" not in research_result:
        return current_files, "Research failed - no results to save."
    
    # Extract the research content
    choices = research_result["research_results"].get("choices", [])
    if not choices:
        return current_files, "Research failed - no content generated."
    
    content = choices[0]["message"]["content"]
    query = research_result["metadata"]["query"] if "metadata" in research_result else "Unknown Query"
    usage_info = research_result.get("usage_info", {})
    
    # Save to files
    updated_files = save_sonar_report_to_files(query, content, usage_info, current_files)
    
    # Create summary for chat
    summary_text = content.split('\n\n')[0] if content else "Research completed successfully."
    
    # Get filenames (they're the last two added)
    file_keys = list(updated_files.keys())
    report_filename = [k for k in file_keys if k.startswith('sonar_research_')][-1]
    summary_filename = [k for k in file_keys if k.startswith('sonar_summary_')][-1]
    
    # Format chat response
    chat_response = format_sonar_chat_response(
        query, usage_info, report_filename, summary_filename, summary_text
    )
    
    return updated_files, chat_response
