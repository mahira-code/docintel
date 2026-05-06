import os
import shutil
from fastapi import FastAPI, UploadFile, File
from src.ingest import extract_text_from_pdf
from src.chunking import chunk_text
from src.vectorstore import VectorStore
from src.rag_chain import answer_question
from src.guardrails import is_prompt_injection
from src.schemas import QueryRequest

app = FastAPI(title="DocIntel RAG API")

vector_store = VectorStore()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ingest")
async def ingest_pdf(file: UploadFile = File(...)):
    os.makedirs("data", exist_ok=True)
    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)
    chunks = chunk_text(text)

    vector_store.add_chunks(chunks, source_name=file.filename)

    return {
        "message": "PDF ingested successfully",
        "filename": file.filename,
        "chunks_created": len(chunks)
    }


@app.post("/query")
def query_doc(request: QueryRequest):
    if is_prompt_injection(request.question):
        return {
            "answer": "This query was blocked because it may contain prompt injection.",
            "sources": []
        }

    results = vector_store.search(request.question)
    response = answer_question(request.question, results)

    return response