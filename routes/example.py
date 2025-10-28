from typing import Optional

from fastapi import APIRouter, Depends, Query

from engine.service import ExampleService


router = APIRouter(prefix="/example", tags=["example"])


def get_service() -> ExampleService:
    return ExampleService()


@router.get("/echo")
def echo(message: Optional[str] = Query(None), service: ExampleService = Depends(get_service)):
    return {"echo": service.echo(message or "")}


