from fastapi import APIRouter
from app.repositories.template_repo import TemplateRepository

router = APIRouter()


@router.post("/templates")
async def create_template(data: dict):
    await TemplateRepository.create_template(data)
    return {"message": "Template created"}