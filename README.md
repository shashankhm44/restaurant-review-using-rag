# Restaurant Review Q&A (RAG with LangChain + Ollama)

## Overview

This project is a simple **Retrieval-Augmented Generation (RAG)**
application that answers user questions about a restaurant using
customer reviews.

It uses: - **LangChain** for orchestration - **Ollama** for the LLM and
embeddings - **ChromaDB** as the vector database - **CSV** dataset
containing restaurant reviews

Instead of relying only on the LLM's knowledge, the application
retrieves the most relevant reviews from the dataset and uses them as
context before generating an answer.

## Features

-   Semantic search over restaurant reviews
-   Local LLM inference using Ollama (`llama3.2`)
-   Local embedding model (`mxbai-embed-large`)
-   Chroma vector database for fast retrieval
-   Interactive command-line chatbot
-   Automatically creates the vector database on first run

## Project Structure

``` text
.
├── main.py                  # Chat application
├── vector.py                # Creates embeddings and vector store
├── realistic_restaurant_reviews.csv
├── requirements.txt
└── chroma_langchain_db/     # Generated automatically
```

## How It Works

1.  Loads restaurant reviews from the CSV dataset.
2.  Converts each review into embeddings using **mxbai-embed-large**.
3.  Stores embeddings in a local **ChromaDB** database.
4.  When a user asks a question:
    -   Top 5 relevant reviews are retrieved.
    -   Reviews are inserted into a prompt.
    -   **llama3.2** generates the final response.

## Tech Stack

-   Python
-   LangChain
-   Ollama
-   ChromaDB
-   Pandas

## Installation

### 1. Clone the repository

``` bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Install dependencies

``` bash
pip install -r requirements.txt
```

### 3. Install Ollama

Download and install Ollama from:

https://ollama.com

### 4. Pull the required models

``` bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

### 5. Run the application

``` bash
python main.py
```

Example:

``` text
Ask your question:
> Is the pizza good?

The assistant searches the review database and answers using the most relevant customer reviews.
```

## Requirements

-   Python 3.10+
-   Ollama
-   llama3.2 model
-   mxbai-embed-large embedding model

## Dataset

The project uses a CSV file containing restaurant reviews with fields
such as:

-   Title
-   Review
-   Rating
-   Date

## Future Improvements

-   Web interface using Streamlit or Gradio
-   Conversation memory
-   Source citations for retrieved reviews
-   Hybrid search (keyword + semantic)
-   Support multiple restaurant datasets

## Acknowledgements

Built using LangChain, Ollama, and ChromaDB as a beginner-friendly RAG
demonstration project.
