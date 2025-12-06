from pydantic import BaseModel, Field

class CreateRecord(BaseModel):
    phone: str = Field(...)
    address: str = Field(...)

class UpdateRecord(BaseModel):
    address: str = Field(...)
