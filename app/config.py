from dotenv import load_dotenv
import os
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Gemini Models
LLM_MODEL = "gemini-2.5-flash"  
# EMBEDDING_MODEL = "models/embedding-004"
EMBEDDING_MODEL = "text-embedding-004"

VECTOR_DB_PATH = "vector_store/faiss_index"