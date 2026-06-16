from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from fastembed import TextEmbedding

client = QdrantClient(path="./qdrant_db")

with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read()

chunks = text.split("\n\n")

embedding_model = TextEmbedding()

embeddings = list(embedding_model.embed(chunks))

vector_size = len(embeddings[0])

try:
    client.delete_collection("student_handbook")
except:
    pass

client.create_collection(
    collection_name="student_handbook",
    vectors_config=VectorParams(
        size=vector_size,
        distance=Distance.COSINE
    )
)

client.upload_collection(
    collection_name="student_handbook",
    vectors=embeddings,
    payload=[{"text": chunk} for chunk in chunks]
)

print("Data successfully stored in Qdrant!")