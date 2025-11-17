from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI
from app.services.rag import rag_query
 
llm = OpenAI(temperature=0)
 
def search_docs(q: str):
    answer, _ = rag_query(q)
    return answer
 
tools = [
    Tool(name="SearchDocs", func=search_docs, description="Search documents using RAG pipeline")
]
 
agent = initialize_agent(tools, llm, agent="zero-shot-react-description")
 
def run_agent(task: str):
    return agent.run(task)