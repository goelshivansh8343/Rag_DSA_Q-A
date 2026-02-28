from fastapi import FastAPI
from app.retriever import get_retriever
from app.generator import generate_answer
from app.logger import log_query

app = FastAPI()

retriever = get_retriever()

@app.post("/ask")
def ask_question(query: str):

    # 🔥 Updated method
    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    answer = generate_answer(query, context)

    log_query(query, answer)

    return {
        "question": query,
        "answer": answer
    }