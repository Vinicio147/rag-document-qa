from fastapi import FastAPI
from app.services.vector_store import query_vector_store
from app.services.llm import generate_answer
from app.models.query import QueryRequest
from fastapi import UploadFile, File
import shutil
import os
from app.services.ingestion import process_pdf
from app.services.vector_store import create_vector_store

app = FastAPI()

@app.post("/query")
def query_docs(request: QueryRequest):
    query = request.query

    docs = query_vector_store(query)

    context = "\n".join([doc.page_content for doc in docs[:2]])
    sources = list(set([doc.metadata.get("source") for doc in docs]))

    answer = generate_answer(query, context)

    return {
        "query": query,
        "answer": answer,
        "sources": sources
    }

@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    file_path = f"data/raw/{file.filename}"

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Process and update vector DB
    chunks = process_pdf(file_path)
    create_vector_store(chunks)

    return {
        "message": f"{file.filename} uploaded and processed successfully",
        "chunks": len(chunks)
    }