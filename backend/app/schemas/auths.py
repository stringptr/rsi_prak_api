from pydantic import BaseModel, Field


class BearerToken(BaseModel):
    access_token: str
    token_type: str = "bearer"
