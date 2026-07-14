from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from datetime import datetime
from app.models.invoice import InvoiceStatus

class InvoiceBase(BaseModel):
    job_id: int = Field(..., example=120, description="The ID of the completed job")
    tenant_id: int = Field(..., example=1, description="The company issuing the invoice")
    amount: float = Field(..., example=150.00, description="The total amount due")
    stripe_invoice_id: Optional[str] = Field(None, example="in_1ABCDEF23456", description="Optional Stripe external reference ID")

class InvoiceCreate(InvoiceBase):
    pass

class InvoiceResponse(InvoiceBase):
    id: int = Field(..., json_schema_extra={"example": 904})
    status: InvoiceStatus = Field(..., json_schema_extra={"example": "draft"})
    created_at: datetime = Field(..., json_schema_extra={"example": "2026-08-10T15:00:00Z"})

    model_config = ConfigDict(from_attributes=True)
