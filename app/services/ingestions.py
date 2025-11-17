from PyPDF2 import PdfReader
from app.services.embeddings import embed_texts
from app.services.vectorstore import collection
from app.utils.chunker import chunk_text
 
def extract_text(file_bytes, file_ext):
    if file_ext == "pdf":
        reader = PdfReader(file_bytes)
        return "\n".join(p.extract_text() for p in reader.pages if p.extract_text())
    else:
        return file_bytes.read().decode("utf-8")
 
def ingest_document(file_bytes, filename):
    ext = filename.split(".")[-1]
    text = extract_text(file_bytes, ext)
    chunks = chunk_text(text)
    embeddings = embed_texts(chunks)
 
    ids = [f"{filename}-{i}" for i in range(len(chunks))]
    metadatas = [{"source": filename, "chunk": i} for i in range(len(chunks))]
 
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
    )
 
    return len(chunks)