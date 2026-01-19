from sentence_transformers import SentenceTransformer

class EmbeddingService:
    def __init__(self):
        # Lightweight, fast, FREE, CPU-friendly
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def get_embedding(self, text: str):
        """
        Generate embedding for a single text
        """
        return self.model.encode(text)

    def get_embeddings(self, texts: list):
        """
        Generate embeddings for multiple texts
        """
        return self.model.encode(texts)
