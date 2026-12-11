# 🤖 Resume RAG Intelligence

An AI-powered resume screening and analysis web application built with
**Python, Flask, LlamaIndex, and OpenAI**.

Resume RAG Intelligence allows users to upload multiple resumes, ask
questions in natural language, and receive AI-generated insights about
candidate skills, education, experience, and suitability for different
job roles.

The application uses a **Retrieval-Augmented Generation (RAG)**
approach. It loads resume documents, creates embeddings, stores them in
a vector index, retrieves relevant content for a user's question, and
uses an OpenAI language model to generate a response.

This project is designed as a local AI-powered resume analysis
application and demonstration of document-based question answering.

------------------------------------------------------------------------

## 📌 Project Overview

Recruiters and HR teams often need to review multiple resumes to
identify candidates who match particular job requirements.

Manually reviewing every resume can take time. This project demonstrates
how AI-powered document retrieval can help users explore resume
information through natural-language questions.

### What this application does

-   Upload multiple resumes through a web interface.
-   Read supported PDF, DOCX, and TXT documents.
-   Create or refresh a vector index using LlamaIndex.
-   Ask questions about uploaded candidates using plain English.
-   Retrieve relevant resume information and generate AI-powered
    answers.
-   Provide a Flask API for application integration.

**Example:** Instead of manually opening every resume, a user can ask:

> Which candidates have Python programming skills?

The application retrieves relevant resume content and generates an
answer using the configured OpenAI model.

------------------------------------------------------------------------

## ✨ Features

### 1. Resume Upload

-   Upload multiple resume documents through the browser.
-   Supports PDF, DOCX, and TXT formats.
-   Stores uploaded resumes in the application's local resume directory.
-   Refreshes the document index when new resumes are uploaded.

### 2. AI-Powered Resume Analysis

-   Ask natural-language questions about candidate resumes.
-   Identify technical skills and educational qualifications.
-   Explore candidate experience and professional backgrounds.
-   Retrieve relevant information from the uploaded documents.

### 3. Candidate Suitability Analysis

Ask questions about candidates and their suitability for roles such as:

-   Data Analyst
-   Data Scientist
-   Python Developer
-   Software Developer

The AI generates responses based on the retrieved resume content. These
responses should be reviewed by a human before making hiring decisions.

### 4. Interactive Web Interface

-   Access the application through a browser.
-   Upload resumes and submit questions.
-   View AI-generated responses.
-   Interact with the resume analysis system without directly running
    notebook cells.

### 5. Flask API

The application exposes HTTP endpoints for health checks, resume
uploads, and resume queries.

These endpoints can be used by other applications or frontend
interfaces.

------------------------------------------------------------------------

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation (RAG) workflow.

``` text
        Resume Documents
        (PDF / DOCX / TXT)
                 |
                 v
        Document Loading
        (LlamaIndex)
                 |
                 v
          Text Processing
           and Chunking
                 |
                 v
          OpenAI Embeddings
                 |
                 v
          Vector Index
          (In-Memory)
                 |
                 v
           User Question
                 |
                 v
          Similarity Search
                 |
                 v
       Relevant Resume Content
                 |
                 v
          OpenAI LLM
                 |
                 v
        AI-Generated Answer
                 |
                 v
          Flask Web Interface
```

### How it works

1.  The user uploads resume documents.
2.  LlamaIndex loads and processes the documents.
3.  The documents are divided into smaller text chunks.
4.  OpenAI embeddings convert the text into vector representations.
5.  LlamaIndex creates an in-memory vector index.
6.  When a user submits a question, relevant document chunks are
    retrieved.
7.  The OpenAI language model generates an answer using the retrieved
    context.
8.  The result is displayed through the web interface or returned
    through the API.

------------------------------------------------------------------------

## 📁 Repository Structure

``` text
Resume-RAG-Intelligence/
|
|-- app.py
|-- Resume_filtering_Llama_index.py
|-- Resume_assistant_Llama_index.py
|
|-- resume_ai/
|   |-- __init__.py
|   |-- config.py
|   |-- engine.py
|   |-- prompts.py
|
|-- templates/
|   |-- index.html
|
|-- static/
|   |-- app.js
|   |-- style.css
|
|-- resumes/
|   |-- .gitkeep
|
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
```

### Main files

  ----------------------------------------------------------------------
  File                                Description
  ----------------------------------- ----------------------------------
  `app.py`                            Main Flask web application

  `resume_ai/engine.py`               Resume indexing, refreshing, and
                                      querying logic

  `resume_ai/config.py`               Application configuration

  `resume_ai/prompts.py`              Prompts used by the AI system

  `templates/index.html`              Web application interface

  `static/app.js`                     Frontend JavaScript

  `static/style.css`                  Frontend styling

  `Resume_filtering_Llama_index.py`   Resume filtering and analysis
                                      interface

  `Resume_assistant_Llama_index.py`   Legacy Flask API implementation

  `requirements.txt`                  Python dependencies

  `.env.example`                      Environment variable template
  ----------------------------------------------------------------------

------------------------------------------------------------------------

## 🛠️ Technology Stack

  Component                 Technology
  ------------------------- -----------------------------
  Programming Language      Python
  Web Framework             Flask
  AI Framework              LlamaIndex
  Large Language Model      OpenAI
  Embedding Model           OpenAI Embeddings
  Retrieval Method          Vector Similarity Search
  Vector Index              LlamaIndex VectorStoreIndex
  Document Processing       LlamaIndex Readers
  Frontend                  HTML, CSS, JavaScript
  Configuration             Environment Variables
  Development Environment   Python / VS Code

------------------------------------------------------------------------

## 🚀 Getting Started

### Prerequisites

Before running the application, make sure you have:

-   Python 3.10 or newer.
-   An OpenAI API key.
-   An internet connection for OpenAI API requests.
-   Git (if cloning the repository).

### 1. Clone the repository

``` bash
git clone https://github.com/Shaiksameenasulthana/Resume-RAG-Intelligence.git

cd Resume-RAG-Intelligence
```

### 2. Create a virtual environment

**Windows:**

``` powershell
py -m venv .venv

.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

``` bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure the OpenAI API key

Create a `.env` file from the provided template.

**Windows PowerShell:**

``` powershell
Copy-Item .env.example .env
```

Open `.env` and add your own API key:

``` env
OPENAI_API_KEY=your_openai_api_key_here
```

**Important:** Never upload your actual `.env` file or API key to
GitHub.

### 5. Add resume documents

Place your authorized test resumes inside the `resumes/` directory.

Supported document formats:

-   PDF
-   DOCX
-   TXT

Do not use real candidate resumes without appropriate permission.

### 6. Start the application

Run:

``` bash
python app.py
```

Open your browser and visit:

``` text
http://127.0.0.1:5000
```

You can now upload resumes and ask questions through the web interface.

------------------------------------------------------------------------

## 🔌 API Endpoints

The Flask application provides the following endpoints:

  Method   Endpoint        Purpose
  -------- --------------- ----------------------------------
  GET      `/`             Opens the web application
  GET      `/api/health`   Checks application status
  POST     `/api/upload`   Uploads resume documents
  POST     `/api/query`    Submits a question about resumes

### Example: Health Check

``` http
GET /api/health
```

### Example: Upload Resumes

``` http
POST /api/upload
```

Send resume files as multipart form data using the field name:

``` text
files
```

### Example: Query Resumes

``` http
POST /api/query
Content-Type: application/json
```

Request body:

``` json
{
  "query": "Which candidates have Python programming skills?"
}
```

The application returns a response containing the generated answer.

------------------------------------------------------------------------

## 💡 Example Questions

You can ask questions such as:

``` text
1. Which candidates have Python programming skills?

2. Identify candidates with experience in SQL.

3. Which candidate is suitable for a Data Analyst role?

4. Find candidates with machine learning experience.

5. Summarize the technical skills of the uploaded candidates.

6. Which candidates have relevant software development experience?

7. Compare candidates based on their technical qualifications.

8. What are the educational qualifications of the candidates?
```

The quality of the responses depends on the information available in the
uploaded resumes and the configured AI models.

------------------------------------------------------------------------

## ⚙️ Configuration and Implementation Notes

### Vector Index

The project uses LlamaIndex's `VectorStoreIndex` to create a vector
index from uploaded resume documents.

The index is maintained in memory and rebuilt when new documents are
uploaded.

### OpenAI Integration

OpenAI is used for:

-   Generating text embeddings.
-   Producing natural-language answers from retrieved resume content.

API access and usage charges may apply depending on your OpenAI account
and model configuration.

### Similarity Retrieval

The retrieval process searches for resume content relevant to the user's
question.

The final answer is generated using the retrieved context. Results may
be incomplete if relevant information is not retrieved or is missing
from the documents.

------------------------------------------------------------------------

## 🔐 Security and Privacy

Resume documents contain personal information and must be handled
carefully.

-   Never commit your OpenAI API key.
-   Store API credentials in `.env`.
-   Keep `.env` excluded through `.gitignore`.
-   Do not upload private candidate resumes to a public GitHub
    repository.
-   Use synthetic or authorized sample resumes for demonstrations.
-   Review data-handling requirements before processing real candidate
    information.
-   Resume content is sent to OpenAI for embedding and AI processing.
-   Do not rely exclusively on AI-generated results for hiring
    decisions.

If an API key is accidentally exposed, revoke it and generate a
replacement. Removing the key from the latest commit does not remove it
from Git history.

------------------------------------------------------------------------

## ⚠️ Limitations

-   **Internet dependency:** OpenAI API calls require an internet
    connection.
-   **API costs:** Embedding and language-model requests may incur
    charges.
-   **In-memory index:** The vector index is not permanently stored and
    must be rebuilt when the application restarts.
-   **Document quality:** Scanned PDFs and poorly formatted documents
    may not produce reliable extracted text.
-   **AI accuracy:** Generated answers may be incomplete, inaccurate, or
    biased.
-   **Local application:** The current Flask development setup is
    intended for local use, not production deployment.
-   **Access control:** The application does not provide a complete
    production-grade authentication and authorization system.

------------------------------------------------------------------------

## 🚧 Possible Future Improvements

-   Persistent vector database integration.
-   OCR support for scanned resume documents.
-   Improved document extraction and structured candidate information.
-   Automated evaluation of retrieval and answer quality.
-   User authentication and access control.
-   Production deployment using a suitable WSGI server.

These are possible future improvements and are not claims about features
currently implemented.

------------------------------------------------------------------------

## 👩‍💻 Author

**Shaik Sameena Sulthana**

-   GitHub:
    [@Shaiksameenasulthana](https://github.com/Shaiksameenasulthana)

------------------------------------------------------------------------

## 📄 License

Add a suitable open-source license before describing this repository as
officially licensed for reuse.

------------------------------------------------------------------------

⭐ If you find this project useful, consider giving the repository a
star!
