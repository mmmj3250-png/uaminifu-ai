from agent_system.llm import generate_response

class AuditAgent:
    def __init__(self):
        self.name = "Audit Agent"

    def run(self, query, context_text, draft=None):
        if not context_text.strip():
            return {"agent": self.name, "answer": "No documents available."}

        draft_text = draft or "No draft supplied. Audit the available evidence."

        prompt = f"""
You are an independent evidence auditor for the Advocates Complaints Commission (ACC).

AUDIT QUESTION:
{query}

DRAFT TO AUDIT:
{draft_text}

SOURCE DOCUMENTS:
{context_text}

TASKS:
- Identify supported claims
- Identify unsupported or weak claims
- Flag contradictions and missing evidence
- Note any overstatements

Provide:
- Overall assessment
- Supported claims
- Unsupported / weak claims
- Contradictions
- Missing evidence
- Recommended corrections
"""
        answer = generate_response(
            prompt,
            system_instruction="You are an independent auditor for the ACC. Be critical, fair and precise."
        )
        return {"agent": self.name, "answer": answer}
