# Sonar Deep Research: Exhaustive Research with Expert-Level Insights

Sonar Deep Research is a powerful AI model designed to conduct exhaustive searches across hundreds of sources, synthesize expert-level insights, and generate detailed, comprehensive reports.

## Pricing

Costs are calculated based on token usage and search requests.

*   **Input Tokens:** $2 per 1 million tokens
*   **Output Tokens:** $8 per 1 million tokens
*   **Citation Tokens:** $2 per 1 million tokens
*   **Search Queries:** $5 per 1,000 requests
*   **Reasoning Tokens:** $3 per 1 million tokens

## Features

*   **Deep Research / Reasoning Model:** Capable of complex analysis and synthesis.
*   **Exhaustive Search:** Searches across hundreds of sources.
*   **128K Context Length:** Can process and reason over very long inputs.
*   **Expert-Level Analysis:** Provides sophisticated subject matter expertise.
*   **Detailed Report Generation:** Outputs include comprehensive analysis with citations.
*   **No Training on Customer Data:** Ensures privacy and data security.

## Real World Use Cases

*   **Academic Research:** Generating comprehensive reports and literature reviews.
*   **Market Analysis:** Providing competitive intelligence and industry insights.
*   **Due Diligence:** Conducting investigative research for business decisions.

## API Usage

### Basic Request

```python
import requests

url = "https://api.perplexity.ai/chat/completions"

payload = {
    "model": "sonar-deep-research",
    "messages": [
        {"role": "user", "content": "Conduct a comprehensive analysis of the quantum computing industry, including technological approaches, key players, market opportunities, regulatory challenges, and commercial viability projections through 2035."}
    ]
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)
print(response.json())

Advanced Features:

Control the computational effort dedicated to each query with the reasoning_effort parameter. This allows you to balance between speed and thoroughness while managing costs by directly impacting the amount of reasoning tokens consumed.Options:
"low": Faster, simpler answers with reduced token usage
"medium": Balanced approach (default)
"high": Deeper, more thorough responses with increased token usage

import requests

url = "https://api.perplexity.ai/chat/completions"

payload = {
    "model": "sonar-deep-research",
    "messages": [
        {"role": "user", "content": "Provide an exhaustive analysis of current approaches to achieving net-zero carbon emissions in heavy industry, including technological solutions, policy frameworks, and economic feasibility across different sectors."}
    ],
    "reasoning_effort": "low"
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)
print(response.json())

### Asynchronous API

For research-intensive tasks that may take longer to process, you can use the async API. This allows you to submit a request and retrieve the results later.

Submit Request:

import requests

url = "https://api.perplexity.ai/async/chat/completions"

payload = {
    "request": {
        "model": "sonar-deep-research",
        "messages": [
            {
                "role": "user",
                "content": "Provide an in-depth analysis of the impact of AI on global job markets over the next decade."
            }
        ]
    }
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)
print(response.json())

Sample Response (Request Submission):

{
  "id": "784312ac-b8fd-405f-99fa-9bcbf48865bb",
  "model": "sonar-deep-research",
  "created_at": 1748565663,
  "started_at": null,
  "completed_at": null,
  "response": null,
  "failed_at": null,
  "error_message": null,
  "status": "CREATED"
}

Retrieve Results:

import requests

request_id = "784312ac-b8fd-405f-99fa-9bcbf48865bb" # Replace with your request ID
url = f"https://api.perplexity.ai/async/chat/completions/{request_id}"

headers = {
    "Authorization": "Bearer <token>"
}

response = requests.get(url, headers=headers)
print(response.json())