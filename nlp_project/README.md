# 🧠 NLP Project — Extraction & API

## 🚀 Objectif

Ce projet implémente un pipeline complet de **traitement de texte (NLP)** autour d’un document PDF fictif.
L’objectif est de :

1. Extraire et nettoyer automatiquement le contenu du fichier PDF ;
2. Identifier et structurer les **chapitres, sections et paragraphes** ;
3. Stocker les données extraites dans une base **MongoDB conteneurisée** ;
4. Fournir une **API FastAPI** exposant ces données (CRUD, filtrage, extraction).

---

## 🧩 Structure du projet

```
nlp_project/
│
├── app/
│   ├── main.py                  # Point d’entrée FastAPI
│   ├── api/routes.py            # Routes API (loadpdf, CRUD, extractions)
│   ├── core/config.py           # Configuration (.env, Mongo)
│   ├── core/database.py         # Connexion MongoDB
│   ├── services/pdf_extractor.py# Extraction et structuration PDF
│   ├── models/document_model.py # Modèles Pydantic
│
├── data/document_fictif.pdf     # Exemple de fichier PDF
├── Dockerfile                   # Image FastAPI
├── docker-compose.yml           # Stack FastAPI + MongoDB
├── requirements.txt             # Dépendances
└── README_FULL.md               # Documentation complète
```

---

## ⚙️ Installation & Lancement

### 1️⃣ Prérequis
- Docker & Docker Compose installés
- Python 3.10+ (si exécution locale)

### 2️⃣ Démarrage rapide avec Docker

```bash
docker-compose up --build
```

> 💡 L’API sera disponible sur : http://localhost:8000  
> MongoDB tourne sur : mongodb://localhost:27017

---

## 🧠 Pipeline NLP

### Étapes automatiques
1. Lecture du fichier PDF via `PyMuPDF` ;
2. Nettoyage du texte (suppression de sauts de lignes inutiles, espaces multiples) ;
3. Détection des chapitres (`1. ...`), sections (`1.1 ...`) et paragraphes ;
4. Structure du document sous forme JSON ;
5. Insertion en base MongoDB.

---

## 🌐 API FastAPI

### Documentation interactive
Accès via Swagger :
```
http://localhost:8000/docs
```

![Swagger](img/image.png)

### Endpoints disponibles

| Méthode | Route | Description |
|----------|--------|-------------|
| `POST` | `/api/loadpdf` | Charge un PDF, extrait et stocke le contenu |
| `GET` | `/api/documents` | Liste tous les documents disponibles |
| `GET` | `/api/documents/{id}` | Retourne le contenu complet d’un document |
| `GET` | `/api/documents/{id}/chapters` | Retourne uniquement les chapitres |
| `GET` | `/api/documents/{id}/sections` | Retourne toutes les sections et paragraphes |
| `DELETE` | `/api/documents/{id}` | Supprime un document |

---

## 🧱 Base de données MongoDB

- Base : `nlp_database`
- Collection : `documents`
- Structure typique :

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

## 🧰 Technologies utilisées

| Catégorie | Outils |
|------------|--------|
| Langage | Python 3.10 |
| Framework API | FastAPI |
| Base de données | MongoDB |
| Parsing PDF | PyMuPDF |
| Conteneurisation | Docker, Docker Compose |
| Client Mongo Async | Motor |
| Configuration | pydantic-settings, python-dotenv |

---

**Livrables :**
- ✅ Code complet fonctionnel
- ✅ Dockerfile + docker-compose
- ✅ PDF traité
- ✅ Captures / tests via API (Swagger, cURL)

---

## 🧪 Exemples d’utilisation

### 📤 Upload d’un PDF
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

### 📋 Lister les documents
```bash
curl http://localhost:8000/api/documents
```

![list](img/list.png)

### 📘 Obtenir un document complet
```bash
curl http://localhost:8000/api/documents/<id>
```

![docID](img/docid.png)

### 📑 Extraire uniquement les chapitres
```bash
curl http://localhost:8000/api/documents/<id>/chapters
```

![chap](img/chap.png)

### 📚 Extraire les sections
```bash
curl http://localhost:8000/api/documents/<id>/sections
```

![sections](img/sections.png)

### 🗑️ Supprimer un document
```bash
curl -X DELETE http://localhost:8000/api/documents/<id>
```

![delete](img/delete.png)