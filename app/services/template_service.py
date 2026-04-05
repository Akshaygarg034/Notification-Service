from app.repositories.template_repo import TemplateRepository


class TemplateService:

    @staticmethod
    async def render(template_id: str, payload: dict):
        template = await TemplateRepository.get_template(template_id)

        if not template:
            raise Exception("Template not found")

        content = template["content"]

        # Simple variable replacement
        for key, value in payload.items():
            content = content.replace(f"{{{{{key}}}}}", str(value))

        return content