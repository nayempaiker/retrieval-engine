import os
from dotenv import load_dotenv

load_dotenv()

# llm
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4o-mini"

# Qdrant
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))

# collections
COLLECTIONS = {
    "sec": {
        "name": "sec_filings",
        "description": "SEC 10-K annual fillings"
    }
}

# embeddings
EMBEDDINGS_MODEL = "BAAI/bge-small-en-v1.5"
EMBEDDING_DIM = 384

# chunking
CHUNK_SIZE = 512
CHUNK_OVERLAP = 64

# retrieval
BM25_TOP_K = 20
DENSE_TOP_K = 20
RERANK_TOP_K = 5
CONFIDENCE_THRESHOLD = 0.4

# eval
WANDB_PROJECT = "retrieval-engine"