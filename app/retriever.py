from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from app.config import VECTOR_DB_PATH


# def get_retriever():

  
#     embeddings = HuggingFaceEmbeddings(
#         model_name="sentence-transformers/all-MiniLM-L6-v2"
#     )

#     vector_store = FAISS.load_local(
#         VECTOR_DB_PATH,
#         embeddings,
#         allow_dangerous_deserialization=True
#     )

#     return vector_store.as_retriever(search_kwargs={"k": 4})



def get_retriever():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )
    
   
    return vector_store.as_retriever(search_kwargs={"k": 4})

