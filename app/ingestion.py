import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from app.config import VECTOR_DB_PATH

load_dotenv()

def ingest_documents(pdf_path: str):

    loader = PyPDFLoader(pdf_path)
    documents = loader.load() 
    

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=250
        
    )

    chunks = splitter.split_documents(documents)

    # ✅ Local embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.from_documents(chunks, embeddings)

    os.makedirs("vector_store", exist_ok=True)
    vector_store.save_local(VECTOR_DB_PATH)

    print("✅ Ingestion Complete!")


if __name__ == "__main__":
    ingest_documents("data/dsa_notes.pdf")