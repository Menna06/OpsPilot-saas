from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.dependencies import get_db, get_current_user
from app.schemas.job import JobCreate, JobResponse
from app.models.job import Job
from app.models.user import User
from app.models.customer import Customer

router = APIRouter()

@router.post("/", response_model=JobResponse)
def create_job(
    job_in: JobCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    customer = db.query(Customer).filter(
        Customer.id == job_in.customer_id, 
        Customer.tenant_id == current_user.tenant_id
    ).first()
    
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found or you don't have access")

    new_job = Job(
        **job_in.model_dump(),
        tenant_id=current_user.tenant_id
    )
    
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    
    return new_job
