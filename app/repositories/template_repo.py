from app.core.db import db


class TemplateRepository:

    @staticmethod
    async def get_template(template_id: str):
        return await db.templates.find_one({"template_id": template_id})

    @staticmethod
    async def create_template(data: dict):
        await db.templates.insert_one(data)