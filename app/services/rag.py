from langchain.llms import OpenAI
from app.services.vectorstore import collection
from app.services.embeddings import embed_texts
 
llm = OpenAI(temperature=0)
 
def rag_query(query: str):
    query_embedding = embed_texts([query])[0]
    results = collection.query(query_embeddings=[query_embedding], n_results=4)
 
    context = "\n".join(results["documents"][0])
    prompt = f"""
    You are a helpful Assistant.
 
    Context:
    {context}
 
    Question: {query}
    Answer:
    """
    answer = llm(prompt)
 
    return answer, results