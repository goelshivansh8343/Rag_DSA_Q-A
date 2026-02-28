from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from app.config import LLM_MODEL, GOOGLE_API_KEY


def generate_answer(query, context):

    llm = ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        google_api_key=GOOGLE_API_KEY,
        temperature=0.2
    )

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""
You are an expert Data Structures and Algorithms assistant.

Answer ONLY using the provided context.
If the answer is not present in context, say:
"I could not find this in the provided notes."

Context:
{context}

Question:
{question}

Provide your answer in the following format:

1️⃣ Concept Explanation  
2️⃣ Optimized Python Code  
3️⃣ Time Complexity  
4️⃣ Space Complexity  
"""
    )

    formatted_prompt = prompt.format(
        context=context,
        question=query
    )

    response = llm.invoke(query)
 

    return response.content

