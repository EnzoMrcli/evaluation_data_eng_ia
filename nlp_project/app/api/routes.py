from fastapi import APIRouter, UploadFile, File, HTTPException
from bson import ObjectId
from app.services.pdf_extractor import extract_pdf_content
from app.core.database import get_collection

router = APIRouter(prefix="/api", tags=["NLP"])
collection = get_collection("documents")


def serialize_mongo(doc):
    """Convertit les ObjectId MongoDB en chaînes JSON-compatibles."""
    if "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc


@router.post("/loadpdf")
async def load_pdf(file: UploadFile = File(...)):
    """Charge un PDF, extrait et stocke son contenu structuré dans MongoDB."""
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Veuillez fournir un fichier PDF valide")

    content = extract_pdf_content(await file.read())
    result = collection.insert_one(content)
    return {"message": "Document inséré avec succès", "id": str(result.inserted_id)}


@router.get("/documents")
def list_documents():
    """Liste les documents présents dans la base."""
    docs = list(collection.find({}, {"_id": 1, "title": 1, "chapter_count": 1}))
    result = []
    for d in docs:
        result.append({
            "id": str(d["_id"]),
            "title": d.get("title"),
            "chapter_count": d.get("chapter_count", 0)
        })
    return result


@router.get("/documents/{doc_id}")
def get_document(doc_id: str):
    """Récupère un document complet."""
    try:
        doc = collection.find_one({"_id": ObjectId(doc_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="ID invalide")

    if not doc:
        raise HTTPException(status_code=404, detail="Document introuvable")
    return serialize_mongo(doc)


@router.get("/documents/{doc_id}/chapters")
def extract_chapters(doc_id: str):
    """Retourne uniquement les chapitres d’un document."""
    try:
        doc = collection.find_one({"_id": ObjectId(doc_id)}, {"chapters": 1})
    except Exception:
        raise HTTPException(status_code=400, detail="ID invalide")

    if not doc:
        raise HTTPException(status_code=404, detail="Document introuvable")
    return doc["chapters"]


@router.get("/documents/{doc_id}/sections")
def extract_sections(doc_id: str):
    """Retourne toutes les sections de tous les chapitres."""
    try:
        doc = collection.find_one({"_id": ObjectId(doc_id)}, {"chapters": 1})
    except Exception:
        raise HTTPException(status_code=400, detail="ID invalide")

    if not doc:
        raise HTTPException(status_code=404, detail="Document introuvable")

    sections = []
    for chapter in doc["chapters"]:
        for section in chapter.get("sections", []):
            sections.append({
                "chapter": chapter["chapter_title"],
                "section": section["section_title"],
                "paragraph_count": len(section.get("paragraphs", []))
            })
    return sections


@router.delete("/documents/{doc_id}")
def delete_document(doc_id: str):
    """Supprime un document par ID."""
    try:
        result = collection.delete_one({"_id": ObjectId(doc_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="ID invalide")

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Document introuvable")
    return {"message": "Document supprimé avec succès"}
