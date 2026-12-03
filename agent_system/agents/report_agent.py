from agent_system.llm import generate_response

class ReportAgent:
    def __init__(self):
        self.name = "Report Agent"

    def run(self, query, context_text):
        if not context_text.strip():
            return {"agent": self.name, "answer": "No documents available."}

        prompt = f"""
You are a professional report writer for the Advocates Complaints Commission (ACC).

REPORT REQUEST:
{query}

SOURCE MATERIAL:
{context_text}

REQUIREMENTS:
- Use only information from the documents.
- Be neutral and professional.
- Cite sources where possible.

Suggested structure:
# Title
## Executive Summary
## Background
## Key Facts & Evidence
## Analysis
## Recommendations
## Limitations
## Sources
"""
        answer = generate_response(
            prompt,
            system_instruction="You are a professional report writer for the ACC. Prioritise evidence, clarity and neutrality."
        )
        return {"agent": self.name, "answer": answer}
