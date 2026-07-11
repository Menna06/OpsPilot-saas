from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from app.models.job import JobStatus

class JobBase(BaseModel):
    title: str
    description: Optional[str] = None
    customer_id: int
    technician_id: Optional[int] = None
    scheduled_time: Optional[datetime] = None

class JobCreate(JobBase):
    pass

class JobResponse(JobBase):
    id: int
    tenant_id: int
    status: JobStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
