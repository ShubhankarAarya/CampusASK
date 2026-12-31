# CampusASK
An AI-powered academic information assistant designed for a Campus, using Retrieval-Augmented Generation (RAG) to provide answers from university documents with source references.

# CampusASK 🎓

### AI-Powered Campus Information Assistant Using Retrieval-Augmented Generation (RAG)

CampusASK is an AI-powered campus information assistant designed to make campus-related information easier to access. It allows users to ask questions in natural language and receive relevant answers from campus documents and approved web sources.

Instead of manually searching through multiple PDFs, notices and circulars, users can interact with CampusASK to find the information they need. The system uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information and generate contextual answers with source references.

---

## 🎯 Project Objectives

- Develop a centralized platform for accessing campus-related information.
- Allow users to ask questions using natural language.
- Extract and process information from different document formats.
- Integrate Retrieval-Augmented Generation (RAG) with Generative AI.
- Retrieve relevant information using semantic search.
- Generate clear and contextual answers using Large Language Models (LLMs).
- Display document names and page references to improve answer traceability.
- Explore automated information extraction from approved web sources.

---

## ✨ Planned Features

- **Document Management:** Upload and manage campus-related documents.
- **Document Processing:** Extract text from PDF and Word documents.
- **OCR Support:** Extract text from scanned documents and images.
- **Semantic Search:** Retrieve relevant information based on the meaning of a query.
- **AI-Powered Question Answering:** Generate natural-language answers using RAG.
- **Source References:** Display relevant document names and page numbers.
- **Website Information Extraction:** Collect information from selected and approved web sources.
- **Role-Based Access:** Provide appropriate permissions for administrators and users.

---

## 🛠️ Proposed Technology Stack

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
| RAG Framework | LlamaIndex |
| Large Language Model | GPT API / Llama |
| RAG Evaluation | RAGAS |

*The technology choices are proposed and may be refined during development.*

---

## 🔄 How CampusASK Works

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

## 🏗️ Project Architecture

The application is planned with a frontend, backend and RAG processing pipeline.

- **Frontend:** User interaction and document management interface.
- **Backend:** Request handling, authentication and application logic.
- **Document Processing:** Extraction, OCR and text chunking.
- **Embedding Model:** Converts text into vector representations.
- **Vector Database:** Stores and retrieves relevant document embeddings.
- **RAG Pipeline:** Connects information retrieval with answer generation.
- **LLM:** Generates understandable responses using retrieved context.

---

## 📁 Planned Project Structure

```text
CampusASK/
│
├── frontend/
│   └── React application
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── services/
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── docs/
│   ├── architecture.md
│   └── project-scope.md
│
├── tests/
│
├── sample-data/
│
├── README.md
└── .gitignore
```

---

## 🚧 Development Roadmap

- [ ] Project initialization and repository setup
- [ ] Frontend development using React
- [ ] Backend development using FastAPI
- [ ] User authentication and access control
- [ ] Document upload and management
- [ ] PDF and Word document text extraction
- [ ] OCR integration for scanned documents
- [ ] Text chunking and embedding generation
- [ ] Qdrant vector database integration
- [ ] RAG pipeline implementation
- [ ] LLM integration
- [ ] Source and page reference generation
- [ ] Website information extraction
- [ ] RAG system evaluation
- [ ] Testing and deployment

---

## 🎯 Expected Outcome

The expected outcome is a functional AI-powered campus information assistant that helps users find relevant information from campus-related documents through natural-language questions.

CampusASK aims to make information retrieval easier, reduce manual document searching and provide contextual answers with traceable sources.

---

## 🔮 Future Enhancements

- Support for additional document formats.
- Multilingual question answering.
- Improved website monitoring and automatic document updates.
- Advanced access control and document permissions.
- Improved retrieval and answer evaluation.
- Deployment for different campus environments.

---

## 📌 Project Status

**Currently Under Development.**

This repository contains the source code, documentation and implementation progress of CampusASK.

---

## 👨‍💻 Author

**Shubhankar Kumar Aarya**

- GitHub: https://github.com/shubhankaraarya
- LinkedIn: https://linkedin.com/shubhankarkumaraarya
- Portfolio: https://shubhankaraarya.github.io/pf/

---

*CampusASK – Ask. Find. Learn.*
