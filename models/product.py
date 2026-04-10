from pydantic import BaseModel, Field


class Product(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    price: float
    description: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    shipped_on: datetime | None = None  # New field for shipping date