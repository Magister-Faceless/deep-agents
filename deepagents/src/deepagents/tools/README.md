# Sonar Deep Research Tool Integration

## Overview

The Perplexity Sonar Deep Research tool has been integrated into the deepagents framework with comprehensive cost management, human-in-the-loop approval, and file system integration.

## Key Features

### ✅ Framework Alignment
- **Fully compatible** with deepagents `interrupt_config` system
- **Proper tool decoration** using `@tool` from langchain_core
- **Virtual file system integration** for long reports
- **Built-in cost estimation** and budget management

### ✅ Async API Support
- **Asynchronous API** support for long-running queries (recommended)
- **Synchronous fallback** for simpler queries
- **Automatic polling** and status monitoring for async requests
- **Timeout handling** (10-minute maximum)

### ✅ File Output for Long Reports
- **Automatic file creation** for reports (typically 5000-15000 words)
- **Summary files** for quick overview in chat
- **Metadata files** with usage statistics
- **UI integration** through deepagents virtual file system

### ✅ Human-in-the-Loop Protection
- **Cost-based approval** for expensive queries (>$20)
- **Effort level approval** for high-cost operations
- **Budget monitoring** with monthly limits
- **User-friendly approval workflow**

## Files Created

### Core Implementation
- `perplexity_sonar_research.py` - Main tool implementation
- `sonar_research_agent.py` - Pre-configured agent with HITL
- `sonar_file_integration.py` - File system integration helpers

### Configuration
- Updated `__init__.py` to export the new tool
- `sonar_usage_guidelines.md` - Comprehensive usage documentation

## Usage Examples

### Basic Agent Creation
```python
from deepagents.agent.sonar_research_agent import create_sonar_research_agent

# Create agent with human-in-the-loop approval
agent = create_sonar_research_agent(
    monthly_budget=100.0,  # $100 monthly limit
    max_single_cost=20.0   # $20 per query limit
)
```

### Query Processing
```python
# Simple query - uses regular tools
simple_query = "What is quantum computing?"

# Complex query - suggests Sonar with approval
complex_query = """
Conduct comprehensive analysis of quantum computing market 
opportunities and challenges through 2035, including 
technological pathways, key players, and commercial viability.
"""

# Agent automatically determines appropriate tool
result = agent.invoke({
    "messages": [{"role": "user", "content": complex_query}]
})
```

### Approval Workflow
```python
from langgraph.prebuilt import Command

config = {"configurable": {"thread_id": "research_1"}}

# Start research
for chunk in agent.stream({"messages": [{"role": "user", "content": query}]}, config):
    print(chunk)
    # Agent pauses here for approval if Sonar is suggested

# User approves
for chunk in agent.stream(Command(resume=[{"type": "accept"}]), config):
    print(chunk)
```

## Cost Management

### Automatic Thresholds
- **Monthly Budget**: $100 default (configurable)
- **Single Query**: $20 maximum without approval
- **High Effort**: Requires explicit approval
- **Query Length**: 50-2000 characters for cost control

### Cost Estimation
- **Low Effort**: $5-8 (2-3 minutes)
- **Medium Effort**: $8-12 (3-4 minutes) - Default
- **High Effort**: $12-20 (4-5 minutes) - Requires approval

### Budget Tracking
```python
# Set custom limits
agent = create_sonar_research_agent(
    monthly_budget=200.0,    # Increase monthly limit
    max_single_cost=50.0     # Allow higher single queries
)
```

## File System Integration

### Automatic File Creation
When Sonar research completes, the following files are automatically created:

1. **Full Report**: `sonar_research_[query]_[timestamp].md`
   - Complete analysis with citations (5000-15000 words)
   - Metadata header with cost and usage info
   - Structured with sections and subsections

2. **Summary**: `sonar_summary_[query]_[timestamp].md`
   - Executive summary for quick review
   - Key findings and conclusions
   - Reference to full report

3. **Metadata**: `sonar_metadata_[timestamp].json`
   - Detailed usage statistics
   - Cost breakdown by token type
   - Performance metrics

### UI Integration
The deep-agents-ui automatically displays these files in the sidebar:
- **Click full report** for complete analysis
- **Click summary** for quick overview
- **Files persist** across sessions with the same thread

## API Configuration

### Environment Variables
```bash
# Required
PERPLEXITY_API_KEY=your_api_key_here

# Optional overrides
SONAR_MONTHLY_BUDGET=100.0
SONAR_MAX_SINGLE_COST=20.0
```

### Async vs Sync API
- **Async (Recommended)**: Better for complex queries, handles timeouts gracefully
- **Sync**: Faster for simple queries, immediate results
- **Auto-selection**: Tool chooses based on query complexity

## Human-in-the-Loop Configuration

### Interrupt Settings
```python
interrupt_config = {
    "perplexity_sonar_deep_research": {
        "allow_ignore": False,    # Must make decision
        "allow_respond": True,    # Can provide context
        "allow_edit": True,       # Can modify parameters
        "allow_accept": True      # Can approve as-is
    }
}
```

### Approval Triggers
- Estimated cost > $20
- High reasoning effort selected
- Monthly budget near limit
- Query complexity assessment

## Best Practices

### When to Use Sonar
✅ **Use for:**
- Academic research requiring multiple sources
- Market analysis and competitive intelligence
- Due diligence for business decisions
- Complex technical analysis
- Policy and regulatory analysis

❌ **Avoid for:**
- Simple factual questions
- Current news queries
- Basic web searches
- Casual information needs

### Cost Optimization
1. **Start with "low" effort** for exploration
2. **Use "medium" for standard analysis** (default)
3. **Reserve "high" for comprehensive reports**
4. **Combine with regular search** for preliminary research
5. **Monitor monthly usage** patterns

### File Management
- **Long reports saved automatically** to files
- **Summary provided in chat** for immediate context
- **Full analysis available** through file system
- **Metadata tracked** for cost analysis

## Troubleshooting

### Common Issues
- **API Key Missing**: Set `PERPLEXITY_API_KEY` environment variable
- **Budget Exceeded**: Check monthly usage, adjust limits if needed
- **Approval Required**: High-cost queries need explicit user approval
- **Timeout**: Async requests may take up to 10 minutes

### Performance Tips
- Use async API for complex queries
- Monitor cost estimates before approval
- Review usage patterns monthly
- Combine with regular tools for efficiency

## Integration Status

✅ **Completed:**
- Framework alignment with deepagents
- Async API support implementation
- File output mechanism for long reports
- Human-in-the-loop configuration
- UI integration through virtual file system

The Sonar Deep Research tool is now fully integrated and ready for production use with comprehensive cost management and user protection.
