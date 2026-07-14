from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class TenantBase(BaseModel):
    name: str = Field(..., example="Apex Plumbing Pros", description="The official name of the company")

class TenantCreate(TenantBase):
    pass

class TenantResponse(TenantBase):
    id: int = Field(..., example=1)
    created_at: datetime = Field(..., example="2026-08-10T14:00:00Z")

    model_config = ConfigDict(from_attributes=True)
