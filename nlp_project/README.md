# 🧠 NLP Project — Extraction & API

## 🚀 Goal

This project implements a **natural language processing (NLP)** pipeline for a fictional PDF. It:

1. Extracts and cleans the PDF text automatically.
2. Identifies and structures **chapters, sections, and paragraphs**.
3. Stores the extracted data in a **containerized MongoDB database**.
4. Exposes the data through a **FastAPI API** (CRUD, filtering, and extraction).

---

## 🧩 Project Structure

```
nlp_project/
│
├── app/
│   ├── main.py                  # FastAPI entry point
│   ├── api/routes.py            # API routes (loadpdf, CRUD, extraction)
│   ├── core/config.py           # Configuration (.env, Mongo)
│   ├── core/database.py         # MongoDB connection
│   ├── services/pdf_extractor.py# PDF extraction and structuring
│   ├── models/document_model.py # Pydantic models
│
├── data/document_fictif.pdf     # Sample PDF file
├── Dockerfile                   # Image FastAPI
├── docker-compose.yml           # Stack FastAPI + MongoDB
├── requirements.txt             # Dependencies
└── README_FULL.md               # Full documentation
```

---

## ⚙️ Setup and Run

### 1️⃣ Requirements
- Docker and Docker Compose
- Python 3.10+ (for local execution)

### 2️⃣ Docker Quick Start

```bash
docker-compose up --build
```

> 💡 The API runs at: http://localhost:8000  
> MongoDB runs at: mongodb://localhost:27017

---

## 🧠 NLP Pipeline

### Pipeline Steps
1. Read the PDF with `PyMuPDF`.
2. Clean the text by removing unnecessary line breaks and extra spaces.
3. Detect chapters (`1. ...`), sections (`1.1 ...`), and paragraphs.
4. Represent the document as structured JSON.
5. Insert the document into MongoDB.

---

## 🌐 FastAPI API

### Interactive Documentation
Open Swagger UI:
```
http://localhost:8000/docs
```

![Swagger](img/image.png)

### Available Endpoints

| Method | Route | Description |
|----------|--------|-------------|
| `POST` | `/api/loadpdf` | Uploads a PDF, extracts its text, and stores the result |
| `GET` | `/api/documents` | Lists stored documents |
| `GET` | `/api/documents/{id}` | Returns the full document |
| `GET` | `/api/documents/{id}/chapters` | Returns only the chapters |
| `GET` | `/api/documents/{id}/sections` | Returns all sections and paragraphs |
| `DELETE` | `/api/documents/{id}` | Deletes a document |

---

## 🧱 MongoDB Database

- Database: `nlp_database`
- Collection: `documents`
- Example structure (the sample PDF is in French):

```json
{
  "_id": "671c17dfb41f09e30f8b10a5",
  "title": "Document PDF Importé",
  "chapter_count": 16,
  "chapters": [
    {
      "chapter_title": "1. Présentation de l’entreprise",
      "sections": [
        {
          "section_title": "1.1 Contexte",
          "paragraphs": ["Texte...", "Autre paragraphe..."]
        }
      ]
    }
  ]
}
```

---

## 🧰 Technology Stack

| Category | Tools |
|------------|--------|
| Language | Python 3.10 |
| API framework | FastAPI |
| Database | MongoDB |
| PDF parsing | PyMuPDF |
| Containerization | Docker, Docker Compose |
| Async MongoDB client | Motor |
| Configuration | pydantic-settings, python-dotenv |

---

**Deliverables:**
- ✅ Working source code
- ✅ Dockerfile + docker-compose
- ✅ Processed PDF
- ✅ API screenshots and tests (Swagger, cURL)

---

## 🧪 Usage Examples

### 📤 Upload a PDF
**(Windows PowerShell)**  
```powershell
curl.exe -X POST http://localhost:8000/api/loadpdf -F "file=@data/document_fictif.pdf"
```
![Upload pdf](img/pdf.png)
![Upload pdf2](img/pdf2.png)

**(Linux / Git Bash)**  
```bash
curl -X POST http://localhost:8000/api/loadpdf -F "file=@data/document_fictif.pdf"
```

### 📋 List documents
```bash
curl http://localhost:8000/api/documents
```

![list](img/list.png)

### 📘 Retrieve a complete document
```bash
curl http://localhost:8000/api/documents/<id>
```

![docID](img/docid.png)

### 📑 Retrieve chapters only
```bash
curl http://localhost:8000/api/documents/<id>/chapters
```

![chap](img/chap.png)

### 📚 Retrieve sections
```bash
curl http://localhost:8000/api/documents/<id>/sections
```

![sections](img/sections.png)

### 🗑️ Delete a document
```bash
curl -X DELETE http://localhost:8000/api/documents/<id>
```

![delete](img/delete.png)
