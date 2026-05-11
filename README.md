# 🚀 Python RAG System Flow

A robust Retrieval-Augmented Generation (RAG) system built with Python, Google Gemini AI, and PostgreSQL (pgvector). This system extracts knowledge from PDF documents, stores them as vector embeddings, and provides intelligent answers to user queries based on the context.

---

## 🏗️ System Architecture

```mermaid
graph TD
    subgraph "Data Ingestion"
        A[PDF Document: iso27001.pdf] --> B[PdfReader: Extract Text]
        B --> C[Text Cleaning & Chunking]
        C --> D[Gemini Embedding API]
        D --> E[(PostgreSQL + pgvector)]
    end

    subgraph "Query & Retrieval"
        F[User Question] --> G[Gemini Embedding API]
        G --> H[Vector Similarity Search]
        E --> H
        H --> I[Context Retrieval: Top 3 Chunks]
    end

    subgraph "Response Generation"
        I --> J[Prompt Engineering]
        F --> J
        J --> K[Gemini 2.5 Flash LLM]
        K --> L[AI Generated Answer]
    end
```

---

## 📂 Project Structure

- `main.py`: The orchestrator for document ingestion and the main query loop.
- `embedding.py`: Handles interaction with Google GenAI for generating vector embeddings.
- `gemini.py`: Manages the LLM response generation using retrieved context.
- `psycopg.py`: Database layer for saving and searching embeddings in PostgreSQL.
- `req.txt`: Project dependencies.
- `.env`: Environment variables (API keys and configurations).

---

## 🛠️ Prerequisites

1.  **Python 3.10+**
2.  **PostgreSQL** with the `pgvector` extension installed.
3.  **Google Gemini API Key** (Google AI Studio).

### Database Setup
Ensure you have a PostgreSQL database and the `pgvector` extension enabled:
```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    content TEXT,
    embedding vector(3072) -- Matches Gemini-embedding-001 dimensionality
);
```

---

## ⚙️ Installation

1.  **Clone the repository:**
    ```bash
    git clone git@github.com:thesampat/PYTHON_RAG.git
    cd PYTHON_RAG
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r req.txt
    ```

4.  **Configure environment variables:**
    Create a `.env` file in the root directory:
    ```env
    GENAIAPI=your_google_gemini_api_key
    ```

---

## 🚀 Usage

### 1. Document Ingestion
To ingest your PDF data into the vector store, uncomment the `doc_ingestion` call in `main.py`:
```python
# main.py
doc_ingestion("iso27001.pdf")
```
Then run:
```bash
python main.py
```

### 2. Querying the System
Once the data is ingested, run the system to start an interactive chat session:
```bash
python main.py
```
**Example:**
```text
Type your question here : What are the main requirements of ISO 27001?
```

---

## 🧩 Core Workflow

1.  **Ingestion**:
    - **Extraction**: Uses `pypdf` to read PDF pages.
    - **Cleaning**: Removes noise and short fragments using regex.
    - **Chunking**: Splits text into 500-character segments.
    - **Embedding**: Converts text to 3072-dimensional vectors via `gemini-embedding-001`.
    - **Storage**: Upserts data into PostgreSQL using the `<->` (L2 distance) or `<#>` (dot product) operator.

2.  **Retrieval**:
    - Converts the user's question into a vector.
    - Finds the most similar document chunks in the database.

3.  **Augmentation**:
    - Injects the relevant chunks into a structured prompt.
    - Sends the prompt to `gemini-2.5-flash` for high-quality, grounded responses.

---

## 🛡️ License
Distributed under the MIT License.
