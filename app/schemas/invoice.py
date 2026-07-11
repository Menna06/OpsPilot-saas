from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from app.models.invoice import InvoiceStatus

class InvoiceBase(BaseModel):
    job_id: int
    tenant_id: int
    amount: float
    stripe_invoice_id: Optional[str] = None

class InvoiceCreate(InvoiceBase):
    pass

class InvoiceResponse(InvoiceBase):
    id: int
    status: InvoiceStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
