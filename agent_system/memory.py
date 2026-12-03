class SimpleMemory:
    def __init__(self):
        self.documents = {}

    def document_exists(self, file_hash):
        return file_hash in self.documents

    def add_document(self, doc):
        self.documents[doc["file_hash"]] = doc

    def get_all_text(self, filename=None):
        texts = []
        for doc in self.documents.values():
            if filename is None or doc["filename"] == filename:
                texts.append(f"=== DOCUMENT: {doc['filename']} ===\n{doc['full_text']}")
        return "\n\n".join(texts)

    def list_documents(self):
        return [
            {
                "filename": d["filename"],
                "file_hash": d["file_hash"],
                "page_count": d["page_count"]
            }
            for d in self.documents.values()
        ]

    def count_documents(self):
        return len(self.documents)
