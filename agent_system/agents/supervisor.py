from agent_system.ingestion import process_pdf
from agent_system.memory import SimpleMemory
from agent_system.agents.research_agent import ResearchAgent
from agent_system.agents.legal_agent import LegalAgent
from agent_system.agents.report_agent import ReportAgent
from agent_system.agents.audit_agent import AuditAgent

class AgentSupervisor:
    def __init__(self):
        self.memory = SimpleMemory()
        self.research_agent = ResearchAgent()
        self.legal_agent = LegalAgent()
        self.report_agent = ReportAgent()
        self.audit_agent = AuditAgent()

    def ingest_pdf(self, file_bytes, filename):
        doc = process_pdf(file_bytes, filename)
        if self.memory.document_exists(doc["file_hash"]):
            return {"status": "duplicate", "filename": filename, "pages": doc["page_count"]}
        self.memory.add_document(doc)
        return {
            "status": "success",
            "filename": filename,
            "pages": doc["page_count"]
        }

    def _get_context(self, filename=None):
        return self.memory.get_all_text(filename=filename)

    def research(self, query, filename=None):
        context = self._get_context(filename)
        return self.research_agent.run(query, context)

    def legal_analysis(self, query, filename=None):
        context = self._get_context(filename)
        return self.legal_agent.run(query, context)

    def generate_report(self, query, filename=None):
        context = self._get_context(filename)
        return self.report_agent.run(query, context)

    def audit(self, query, draft=None, filename=None):
        context = self._get_context(filename)
        return self.audit_agent.run(query, context, draft=draft)

    def run_workflow(self, query, mode="research", filename=None):
        mode = mode.lower().strip()

        if mode == "research":
            return self.research(query, filename)
        if mode == "legal":
            return self.legal_analysis(query, filename)
        if mode == "report":
            return self.generate_report(query, filename)
        if mode == "audit":
            return self.audit(query, filename=filename)

        if mode == "full":
            research = self.research(query, filename)
            legal = self.legal_analysis(query, filename)

            combined = f"RESEARCH:\n{research['answer']}\n\nLEGAL:\n{legal['answer']}"
            report = self.report_agent.run(
                query + "\n\nUse this research and legal analysis:\n" + combined,
                self._get_context(filename)
            )
            audit = self.audit_agent.run(
                query,
                self._get_context(filename),
                draft=report["answer"]
            )

            return {
                "workflow": "full",
                "research": research,
                "legal": legal,
                "report": report,
                "audit": audit
            }

        raise ValueError(f"Unknown mode: {mode}")
