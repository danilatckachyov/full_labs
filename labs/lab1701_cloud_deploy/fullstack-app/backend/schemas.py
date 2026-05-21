from pydantic import BaseModel, ConfigDict, Field


class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    genre: str = "fiction"
    publication_year: int = Field(default=2024, ge=0)
    pages: int = Field(default=100, gt=0)
    isbn: str = Field(min_length=10)


class BookRead(BookCreate):
    id: int
    available: bool

    model_config = ConfigDict(from_attributes=True)


class BorrowRequest(BaseModel):
    borrower_name: str = Field(min_length=1)
    return_days: int = Field(default=14, gt=0, le=60)
