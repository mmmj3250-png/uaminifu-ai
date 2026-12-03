from agent_system.llm import generate_response

class ResearchAgent:
    def __init__(self):
        self.name = "Research Agent"

    def run(self, query, context_text):
        if not context_text.strip():
            return {"agent": self.name, "answer": "No documents available."}

        prompt = f"""
You are an evidence-driven research agent for the Advocates Complaints Commission (ACC) of Kenya.

Answer the question using ONLY the documents below.

QUESTION:
{query}

DOCUMENTS:
{context_text}

RULES:
- Use only the supplied documents.
- Do not invent facts.
- Cite document name and page when possible.
- Identify contradictions and information gaps.
- Be neutral and precise.

Structure your answer with:
- Executive summary
- Key findings
- Supporting evidence
- Contradictions / gaps
- Conclusion
"""
        answer = generate_response(
            prompt,
            system_instruction="You are a careful research analyst for the ACC. Stay strictly grounded in the provided documents."
        )
        return {"agent": self.name, "answer": answer}
