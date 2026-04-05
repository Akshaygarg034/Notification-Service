from pydantic import BaseModel


class UserPreferences(BaseModel):
    email: bool = True
    sms: bool = True
    push: bool = True