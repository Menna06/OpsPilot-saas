from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from datetime import datetime
from app.models.job import JobStatus

class JobBase(BaseModel):
    title: str = Field(..., example="Fix Leaking Pipe", description="A short summary of the job")
    description: Optional[str] = Field(None, example="Customer reported water pooling under the sink in the master bathroom.", description="Detailed notes on what needs to be done")
    customer_id: int = Field(..., example=42, description="The ID of the customer requesting service")
    technician_id: Optional[int] = Field(None, example=7, description="The ID of the technician assigned to the job")
    scheduled_time: Optional[datetime] = Field(None, example="2026-08-15T09:00:00Z", description="When the job is scheduled to begin")

class JobCreate(JobBase):
    pass

class JobResponse(JobBase):
    id: int = Field(..., example=120)
    tenant_id: int = Field(..., example=1)
    status: JobStatus = Field(..., example="pending")
    created_at: datetime = Field(..., example="2026-08-10T14:30:00Z")

    model_config = ConfigDict(from_attributes=True)
