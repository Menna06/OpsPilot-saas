from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.invoice import Invoice
from app.models.job import Job
from app.schemas.invoice import InvoiceCreate, InvoiceResponse
from app.core.tasks import generate_pdf_and_email_invoice

router = APIRouter()

@router.post("/", response_model=InvoiceResponse, status_code=status.HTTP_201_CREATED)
def create_invoice(invoice: InvoiceCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    job = db.query(Job).filter(Job.id == invoice.job_id, Job.tenant_id == current_user.tenant_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found or does not belong to your company.")
    
    db_invoice = Invoice(
        tenant_id=current_user.tenant_id,
        job_id=invoice.job_id,
        amount=invoice.amount,
        stripe_invoice_id=invoice.stripe_invoice_id
    )
    
    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)
    
    background_tasks.add_task(generate_pdf_and_email_invoice, db_invoice.id, current_user.tenant_id, db_invoice.amount)
    
    return db_invoice

@router.get("/", response_model=List[InvoiceResponse])
def get_invoices(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    invoices = db.query(Invoice).filter(Invoice.tenant_id == current_user.tenant_id).offset(skip).limit(limit).all()
    return invoices
