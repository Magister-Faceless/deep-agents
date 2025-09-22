# Research Agent

Based on my analysis of the CORE API and Perplexity documentation, I've identified several powerful new agents and tools that would significantly enhance your deepagents project for scientific researchers. These capabilities align perfectly with your goal of creating a Claude Code-like system for long-horizon research tasks.

## 🚀 **New Tools & Agents for Scientific Research**

### **1. CORE API Integration Tools**

**LiteratureSearchTool** - Scientific Paper Discovery
```python
def literature_search(
    query: str,
    year_from: int = None,
    year_to: int = None,
    has_full_text: bool = False,
    max_results: int = 50
) -> list[dict]:
    """Search CORE's database of millions of open access papers"""
```
- **Purpose**: Find relevant academic papers by topic, author, or keyword
- **Advanced Features**: 
  - Boolean queries: `title:"machine learning" AND yearPublished>2020`
  - Field-specific searches: `authors:"John Smith"`
  - Full-text availability filtering
  - Date range filtering

**FullTextRetrievalTool** - Paper Content Extraction
```python
def retrieve_full_text(
    paper_id: str,
    download_url: bool = False
) -> dict:
    """Get full text content of research papers when available"""
```
- **Purpose**: Extract complete paper content for deep analysis
- **Features**: 
  - PDF download links
  - Text content extraction
  - Citation information
  - Author affiliations

**JournalAnalysisTool** - Publication Venue Assessment
```python
def analyze_journal(
    journal_name: str,
    metrics_required: bool = True
) -> dict:
    """Analyze journal impact, scope, and submission guidelines"""
```
- **Purpose**: Help researchers identify appropriate publication venues
- **Features**: Impact factors, editorial boards, submission guidelines

### **2. Perplexity Integration Tools**

**DeepResearchTool** - Comprehensive Internet Research
```python
def deep_research(
    query: str,
    reasoning_effort: Literal["low", "medium", "high"] = "medium",
    search_mode: Literal["general", "academic"] = "academic",
    domain_filter: list[str] = None,
    search_after_date: str = None
) -> dict:
    """Conduct exhaustive research with expert-level insights"""
```
- **Purpose**: Perform deep research across hundreds of sources
- **Advanced Features**:
  - Academic mode: Prioritize scholarly sources
  - Domain filtering: Restrict to trusted domains (e.g., `["nature.com", "science.org"]`)
  - Reasoning effort levels: Balance speed vs. thoroughness
  - Citation generation with source tracking

**PDFAnalysisTool** - Document Analysis
```python
def analyze_pdf(
    pdf_url: str,
    query: str = None,
    analysis_type: Literal["summarize", "extract", "question"] = "summarize"
) -> dict:
    """Analyze PDF documents with Q&A capabilities"""
```
- **Purpose**: Process research papers, reports, and academic documents
- **Features**:
  - Automatic summarization
  - Specific question answering
  - Information extraction
  - Multi-language support

**ScholarlySearchTool** - Academic-Focused Search
```python
def scholarly_search(
    topic: str,
    search_context_size: Literal["low", "medium", "high"] = "high",
    date_filter: str = None
) -> dict:
    """Search specifically for academic and peer-reviewed sources"""
```
- **Purpose**: Find high-quality academic sources
- **Features**: Prioritizes journals, conferences, and institutional repositories

## 🧠 **Specialized Research Agents**

### **1. LiteratureReviewAgent** - Systematic Literature Reviews
```python
literature_agent = {
    "name": "literature-review-agent",
    "description": "Specialized for systematic literature reviews and meta-analysis",
    "prompt": """You are an expert systematic reviewer. Your task is to:
    
    1. Define clear inclusion/exclusion criteria
    2. Search across multiple databases (CORE, PubMed, Google Scholar)
    3. Extract key findings and methodologies
    4. Identify research gaps and trends
    5. Generate synthesis tables and summary statistics
    
    Always prioritize recent, high-impact publications.""",
    "tools": ["literature_search", "deep_research", "scholarly_search"],
    "model_settings": {
        "temperature": 0.1,  # Deterministic for systematic reviews
        "max_tokens": 8192
    }
}
```

### **2. PaperAnalysisAgent** - Deep Paper Analysis
```python
analysis_agent = {
    "name": "paper-analysis-agent", 
    "description": "Deep analysis of research papers and technical documents",
    "prompt": """You are a research paper analysis specialist. For each paper:
    
    1. Extract methodology, results, and conclusions
    2. Identify strengths and limitations
    3. Assess novelty and impact
    4. Connect to related work
    5. Suggest future research directions
    
    Use PDF analysis tools for thorough examination.""",
    "tools": ["retrieve_full_text", "analyze_pdf", "deep_research"],
    "model_settings": {
        "temperature": 0.2,
        "max_tokens": 4096
    }
}
```

### **3. SynthesisAgent** - Knowledge Synthesis & Report Writing
```python
synthesis_agent = {
    "name": "research-synthesis-agent",
    "description": "Synthesize findings and write comprehensive research reports",
    "prompt": """You are a scientific writing expert. Your responsibilities:
    
    1. Synthesize findings from multiple sources
    2. Identify patterns and contradictions
    3. Generate evidence-based conclusions
    4. Write structured academic reports
    5. Ensure proper citation formatting
    
    Create reports with clear sections: Introduction, Methods, Results, Discussion, Conclusion.""",
    "tools": ["deep_research", "analyze_pdf", "literature_search"],
    "model_settings": {
        "temperature": 0.3,  # Creative but structured
        "max_tokens": 8192
    }
}
```

### **4. GrantProposalAgent** - Research Proposal Development
```python
proposal_agent = {
    "name": "grant-proposal-agent",
    "description": "Specialized in developing competitive research proposals",
    "prompt": """You are a research proposal development specialist:
    
    1. Analyze funding opportunity requirements
    2. Identify research gaps and opportunities
    3. Develop compelling research questions
    4. Create detailed methodology sections
    5. Write persuasive impact statements
    6. Ensure compliance with submission guidelines
    
    Focus on innovation, feasibility, and broader impacts.""",
    "tools": ["literature_search", "deep_research", "journal_analysis"],
    "model_settings": {
        "temperature": 0.4,  # Creative proposal writing
        "max_tokens": 8192
    }
}
```

## 🔧 **Integration Architecture**

### **Enhanced DeepAgent Configuration**
```python
from deepagents import create_deep_agent

# Enhanced scientific research agent
scientific_agent = create_deep_agent(
    tools=[
        # CORE API Tools
        "literature_search", "retrieve_full_text", "analyze_pdf",
        # Perplexity Tools  
        "deep_research", "scholarly_search", "pdf_analysis",
        # Existing tools
        "write_file", "read_file", "edit_file"
    ],
    instructions="""You are an expert scientific research assistant. Your capabilities:
    
    - Conduct systematic literature reviews
    - Analyze research papers in depth
    - Synthesize findings across studies
    - Generate research proposals
    - Write academic reports with proper citations
    
    Always prioritize peer-reviewed, high-quality sources.""",
    subagents=[
        literature_agent, analysis_agent, synthesis_agent, proposal_agent
    ],
    model="sonar-deep-research",  # Perplexity model
    builtin_tools=["write_todos", "write_file", "read_file", "edit_file"]
)
```

## 📈 **Key Advantages for Scientific Researchers**

1. **Comprehensive Literature Access**: CORE API provides access to millions of open access papers
2. **Deep Research Capabilities**: Perplexity's deep research can analyze hundreds of sources
3. **Academic Focus**: Scholarly search modes prioritize peer-reviewed content
4. **Document Analysis**: PDF analysis tools can process research papers automatically
5. **Systematic Workflows**: Specialized agents handle different research phases
6. **Quality Control**: Citation tracking and source verification
7. **Iterative Refinement**: Built-in critique and improvement cycles

## 🎯 **Target Use Cases**

- **Systematic Literature Reviews**: Automated searching and synthesis
- **Research Proposal Development**: Gap analysis and methodology design
- **Paper Analysis**: Deep reading and critique of research literature  
- **Knowledge Synthesis**: Creating comprehensive research reports
- **Grant Writing**: Developing competitive funding proposals
- **Meta-Analysis**: Statistical synthesis of research findings

This integration would transform your deepagents project into a comprehensive scientific research platform, providing researchers with AI-powered assistance throughout the entire research lifecycle - from initial literature searches to final report writing and publication preparation.