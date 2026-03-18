class RagService:
    def retrieve_placeholder(self, query: str) -> dict[str, object]:
        return {
            "query": query,
            "documents": [],
            "message": "RAG skeleton is ready. Add embedding/retrieval strategy for your project.",
        }
