
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from typing import Any
import json

from app.api.routes import router


class PrettyJSONResponse(JSONResponse):
    """JSONResponse qui pretty-print le JSON avec une indentation de 2 espaces.

    Utiliser comme `default_response_class` pour que toutes les réponses JSON
    envoyées par FastAPI soient indentées de 2 espaces.
    """

    def render(self, content: Any) -> bytes:
        # starlette's JSONResponse.render utilise json.dumps sous le capot ; on l'adapte
        return json.dumps(
            content,
            ensure_ascii=False,
            allow_nan=False,
            indent=2,
            separators=(", ", ": ")
        ).encode("utf-8")


app = FastAPI(
    title="NLP PDF Extractor API",
    description="API pour extraire, structurer et stocker du texte depuis un PDF",
    version="1.0.0",
    default_response_class=PrettyJSONResponse,
)


app.include_router(router)

@app.get("/")
def root():
    return {"message": "Bienvenue sur l'API NLP : docs à localhost:8000/docs"}
