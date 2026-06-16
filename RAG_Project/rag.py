import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from fastembed import TextEmbedding
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

client = QdrantClient(path="./qdrant_db")

embedding_model = TextEmbedding()

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro"
)

query = input("Ask a question: ")

query_embedding = list(
    embedding_model.embed([query])
)[0]

results = client.query_points(
    collection_name="student_handbook",
    query=query_embedding,
    limit=3
).points

context = "\n".join(
    point.payload["text"]
    for point in results
)

prompt = f"""
You are a RAG assistant.

Answer ONLY using the provided context.

Context:
{context}

Question:
{query}

If the answer is not present in the context,
respond with:
I don't know.
"""

print("\nAnswer:\n")

if context.strip():
    print(context)
else:
    print("I don't know.")
    
client.close()   