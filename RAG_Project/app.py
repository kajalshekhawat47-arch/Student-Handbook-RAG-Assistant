import streamlit as st
from qdrant_client import QdrantClient
from fastembed import TextEmbedding

st.set_page_config(page_title="Student Handbook RAG", page_icon="📚")

st.title("📚 Student Handbook RAG Assistant")
st.write("Ask questions from the Student Placement Handbook")

client = QdrantClient(path="./qdrant_db")
embedding_model = TextEmbedding()

question = st.text_input("Enter your question")

if st.button("Get Answer"):

    query_embedding = list(
        embedding_model.embed([question])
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

    st.subheader("Retrieved Context")
    st.info(context)

    st.subheader("Generated Answer")

    if context:
        st.success(context)
    else:
        st.error("I don't know.")