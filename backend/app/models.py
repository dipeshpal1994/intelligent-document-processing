from pydantic import BaseModel, Field


class DocumentInput(BaseModel):
    file_name: str = Field(min_length=1, max_length=300)
    content: str = Field(min_length=1, max_length=500_000)
    document_type: str = Field(default="unknown", min_length=1, max_length=100)


class ReviewInput(BaseModel):
    fields: dict[str, str]
    reviewer: str = Field(min_length=1, max_length=100)
