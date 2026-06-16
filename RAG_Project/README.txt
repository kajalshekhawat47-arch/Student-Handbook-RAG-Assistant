# RAG-Based Question Answering System

## Project Overview

This project implements a Retrieval-Augmented Generation (RAG) pipeline using FastEmbed, Qdrant Vector Database, and Gemini.

The system allows users to ask questions about a provided dataset. Relevant information is retrieved from the vector database and used to answer the user's query.

## Technologies Used

* Python 3.12
* FastEmbed
* Qdrant Vector Database
* Google Gemini API
* Streamlit
* LangChain

## Project Structure

RAG_Project/

├── data.txt

├── ingest.py

├── rag.py

├── app.py

├── README.md

├── .env

└── qdrant_db/

## Workflow

### 1. Data Ingestion

The dataset stored in `data.txt` is divided into chunks.

### 2. Embedding Generation

FastEmbed converts each text chunk into vector embeddings.

### 3. Vector Storage

The generated embeddings are stored in Qdrant Vector Database.

### 4. User Query

The user enters a question through the Streamlit interface.

### 5. Retrieval

The query is converted into embeddings and relevant chunks are retrieved from Qdrant using similarity search.

### 6. Generation

The retrieved context is passed to Gemini for generating the final response.

## Features

* Semantic Search
* Fast Vector Retrieval
* Local Qdrant Storage
* Interactive Streamlit Interface
* Retrieval-Augmented Generation (RAG)

## Dataset

The project uses a sample Student Placement Handbook dataset containing information such as:

* Placement Eligibility Criteria
* Resume Guidelines
* Dress Code
* Placement Cell Information
* Placement Policies

## Installation

Install the required packages:

pip install streamlit

pip install qdrant-client

pip install fastembed

pip install langchain

pip install langchain-google-genai

pip install python-dotenv

## Running the Project

### Step 1: Store Data in Qdrant

python ingest.py

### Step 2: Launch the Streamlit Application

python -m streamlit run app.py

### Step 3: Open the Browser

http://localhost:8501

## Sample Questions

* What is the minimum CGPA required for placements?
* What is the dress code during placement drives?
* How many pages should a resume have?

## Outcome

The project successfully demonstrates a complete RAG pipeline using:

* FastEmbed for embedding generation
* Qdrant for vector storage and retrieval
* Gemini for answer generation
* Streamlit for user interaction

This project was developed as part of the Sysquare AI Internship Program.
