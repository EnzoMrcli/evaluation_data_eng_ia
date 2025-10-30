import fitz  # PyMuPDF
import re
from io import BytesIO

def extract_pdf_content(pdf_bytes: bytes) -> dict:
    """
    Extrait, nettoie et structure le contenu d'un PDF.
    Retourne un dictionnaire structuré avec chapitres, sections et paragraphes.
    """
    doc = fitz.open(stream=BytesIO(pdf_bytes), filetype="pdf")
    text = "\n".join(page.get_text("text") for page in doc)
    doc.close()

    # Nettoyage : supprimer espaces inutiles et lignes vides
    text = re.sub(r'\n{2,}', '\n', text.strip())
    text = re.sub(r'[ \t]+', ' ', text)

    # Découpage : Chapitres / Sections / Paragraphes
    chapters = re.split(r'\n(?=\d+\.\s)', text)  # ex: 1. Présentation...
    structured = []

    for ch in chapters:
        ch = ch.strip()
        if not ch:
            continue

        # Titre du chapitre
        lines = ch.split("\n")
        title = lines[0].strip()
        body = "\n".join(lines[1:]).strip()

        # Sous-sections (ex: 1.1, 2.1, etc.)
        sections = re.split(r'\n(?=\d+\.\d+\s)', body)
        structured_sections = []

        for sec in sections:
            sec = sec.strip()
            if not sec:
                continue

            sub_lines = sec.split("\n")
            sec_title = sub_lines[0].strip()
            paragraphs = [p.strip() for p in re.split(r'\n(?=[A-ZÉÈÊÎÔ])', sec) if len(p.strip()) > 30]

            structured_sections.append({
                "section_title": sec_title,
                "paragraphs": paragraphs
            })

        structured.append({
            "chapter_title": title,
            "sections": structured_sections
        })

    return {
        "title": "Document PDF Importé",
        "chapter_count": len(structured),
        "chapters": structured
    }
