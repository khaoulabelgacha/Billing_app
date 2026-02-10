from typing import Optional
from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class EnterpriseBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)
    siren: str = Field(..., min_length=9, max_length=9)
    siret: str = Field(..., min_length=14, max_length=14)
    vat_number: Optional[str] = Field(None, max_length=20)
    phone: Optional[str] = Field(None, max_length=20)
    address: str = Field(..., max_length=500)
    country: str = Field(default="France", max_length=100)


class EnterpriseCreate(EnterpriseBase):
    pass


class EnterpriseRead(EnterpriseBase):
    id: int

    vat_number: str | None
    phone: str | None
    address: str
    country: str

    is_active: bool
    created_at: datetime
    updated_at: datetime

    # To Read directly an ORM object
    model_config = ConfigDict(from_attributes=True)


class EnterpriseUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=255)

    vat_number: Optional[str] = Field(None, max_length=20)
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    country: Optional[str] = Field(None, max_length=100)

    is_active: Optional[bool] = None

