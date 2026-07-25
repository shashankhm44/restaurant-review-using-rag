from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering customers' questions based on user reviews.

These are some relevant reviews:
{reviews}

This is the user's question:
{question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("---------------------------------------------")
    question=input("Ask your question (q to quit):")
    print("---------------------------------------------")
    if question=="q":
        break
    reviews=retriever.invoke(question)
    result = chain.invoke({
    "reviews": reviews,
    "question": question})
    print(result)