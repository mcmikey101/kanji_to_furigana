from pydantic import BaseModel, Field


class FuriganaRequest(BaseModel):
    text: str = Field(
        min_length=1,
        max_length=500,
        example="私の猫は可愛いです",
        description="Japanese text to convert to furigana"
    )