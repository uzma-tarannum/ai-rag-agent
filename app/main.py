from fastapi import FastAPI
from app.routes import ingest, query, agent
 
app = FastAPI(title="AI RAG + Agent POC")
 
app.include_router(ingest.router)
app.include_router(query.router)
app.include_router(agent.router)
 
@app.get("/")
def root():
    return {"message": "AI RAG & Agent POC is running"}