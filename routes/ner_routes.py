# routes/ner_routes.py
from fastapi import APIRouter
from engine.ner_service import NERService

router = APIRouter()

@router.post("/ner")
def perform_ner(text: str):
    entities = NERService.extract_entities(text)
    return {"entities": entities}
