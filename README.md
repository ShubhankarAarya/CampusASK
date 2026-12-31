# CampusASK

### AI-Powered Campus Information Assistant Using Retrieval-Augmented Generation (RAG)

CampusASK is an AI-powered campus information assistant designed to make campus-related information easier to access. It allows users to ask questions in natural language and receive relevant answers from campus documents and approved web sources.

Instead of manually searching through multiple PDFs, notices and circulars, users can interact with CampusASK to find the information they need. The system uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information and generate contextual answers with source references.

---

## Project Objectives

- Develop a centralized platform for accessing campus-related information.
- Allow users to ask questions using natural language.
- Extract and process information from different document formats.
- Integrate Retrieval-Augmented Generation (RAG) with Generative AI.
- Retrieve relevant information using semantic search.
- Generate clear and contextual answers using Large Language Models (LLMs).
- Display document names and page references to improve answer traceability.
- Explore automated information extraction from approved web sources.

---

## Planned Features

- **Document Management:** Upload and manage campus-related documents.
- **Document Processing:** Extract text from PDF and Word documents.
- **OCR Support:** Extract text from scanned documents and images.
- **Semantic Search:** Retrieve relevant information based on the meaning of a query.
- **AI-Powered Question Answering:** Generate natural-language answers using RAG.
- **Source References:** Display relevant document names and page numbers.
- **Website Information Extraction:** Collect information from selected and approved web sources.
- **Role-Based Access:** Provide appropriate permissions for administrators and users.

---

## Proposed Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Backend | FastAPI |
| Programming Language | Python |
| PDF Processing | PyMuPDF |
| Word Document Processing | python-docx |
| OCR | PaddleOCR / Tesseract |
| Text Chunking | Python |
| Embedding Model | Sentence Transformers |
| Vector Database | Qdrant |
| RAG Framework | To be evaluated |
| Large Language Model | Provider to be evaluated |
| RAG Evaluation | To be evaluated |

*Technology choices will be confirmed through implementation and testing. The project will favour reliable, maintainable options with reasonable deployment cost.*

---

## How CampusASK Works

The application follows a Retrieval-Augmented Generation workflow.

1. **Data Collection:** Collect information from uploaded documents and approved web sources.
2. **Text Extraction:** Extract readable text from documents using suitable processing tools.
3. **OCR Processing:** Convert scanned documents and images into machine-readable text.
4. **Text Chunking:** Divide extracted text into smaller meaningful sections.
5. **Embedding Generation:** Convert text chunks into numerical vector representations.
6. **Vector Storage:** Store embeddings and relevant metadata in Qdrant.
7. **Information Retrieval:** Retrieve relevant document sections when a user asks a question.
8. **Answer Generation:** Provide retrieved information to an LLM as context.
9. **Response Generation:** Generate a contextual answer and display available source references.

---

## Architecture

CampusASK will use a **modular monolithic architecture**: one backend application with separate modules for different responsibilities. This keeps development and deployment manageable while allowing the codebase to grow in an organised way.

- **Frontend:** User interaction and document management interface.
- **Backend:** Request handling, authentication, permissions, and application logic.
- **Document Processing:** Extraction, OCR, and text preparation.
- **Embedding and Retrieval:** Converts text into vectors and retrieves relevant content.
- **Vector Database:** Stores and searches document embeddings and metadata.
- **RAG Pipeline:** Connects retrieval with answer generation.
- **LLM Integration:** Generates answers using retrieved context.

The backend is designed to remain modular. Components will only be separated into independent services later if testing shows a clear need.

---

## Repository Structure

```text
CampusASK/
├── frontend/                 # React user interface
├── backend/
│   └── app/
│       ├── api/              # API routes
│       ├── core/             # Settings and shared application utilities
│       ├── database/         # Database connection and persistence
│       ├── auth/             # Authentication
│       ├── documents/        # Document management
│       ├── processing/       # Document extraction and background processing
│       ├── permissions/      # Role and document access control
│       └── rag/              # Retrieval-Augmented Generation
├── docs/                     # Architecture and project documentation
├── tests/                    # Automated tests
├── .gitignore
├── LICENSE
└── README.md
```

Each backend module belongs to the same FastAPI application; these folders are not separate microservices.

---

## Local Development Setup

The repository structure is being prepared first. The backend and frontend setup instructions will be added with their respective implementation tasks.

Planned local prerequisites:
- Python (backend)
- Node.js and npm (frontend)
- PostgreSQL (application database)

Do not commit passwords, API keys, tokens, or local environment files. Use environment variables and local `.env` files that are excluded by `.gitignore`.

---

## Development Roadmap

- [ ] Project foundation and repository setup
- [ ] Authentication and access control
- [ ] Document upload and processing
- [ ] Embedding generation and Qdrant integration
- [ ] Hybrid retrieval and RAG pipeline
- [ ] LLM integration and source references
- [ ] Approved website information extraction
- [ ] Evaluation, testing, and cloud deployment

See the [GitHub Issues](https://github.com/ShubhankarAarya/CampusASK/issues) for implementation tasks and progress.

---

## Expected Outcome

The expected outcome is a functional AI-powered campus information assistant that helps users find relevant information from campus-related documents through natural-language questions.

CampusASK aims to make information retrieval easier, reduce manual document searching, and provide contextual answers with traceable sources.

---

## Project Status

**Currently Under Development.**

This repository contains the source code, documentation, and implementation progress of CampusASK.

---

## Author

**Shubhankar Kumar**

- GitHub: https://github.com/shubhankaraarya
- LinkedIn: https://linkedin.com/shubhankarkumaraarya
- Portfolio: https://shubhankaraarya.github.io/pf/
