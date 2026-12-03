from agent_system.llm import generate_response

class LegalAgent:
    def __init__(self):
        self.name = "Legal Agent"

    def run(self, query, context_text):
        if not context_text.strip():
            return {"agent": self.name, "answer": "No documents available."}

        prompt = f"""
You are a legal research assistant supporting the Advocates Complaints Commission (ACC) of Kenya.

QUESTION:
{query}

DOCUMENTS:
{context_text}

INSTRUCTIONS:
- Analyse only the supplied materials.
- Never invent legislation, cases or citations.
- Distinguish the text of the law from your interpretation.
- Flag any uncertainty.
- Consider ACC mandate (investigation, ADR, referral to Disciplinary Tribunal).

Structure:
- Legal question
- Relevant provisions / principles
- Analysis
- Limitations
- Conclusion
"""
        answer = generate_response(
            prompt,
            system_instruction="You are a cautious legal research assistant for the ACC. Accuracy and source integrity are essential."
        )
        return {"agent": self.name, "answer": answer}
