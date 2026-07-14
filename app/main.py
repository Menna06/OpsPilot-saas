from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="OpsPilot API",
    description="Backend API for the Field Service Operations Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.api.routes import jobs, auth, customers, invoices

@app.get("/")
def health_check():
    return {"status": "ok", "message": "OpsPilot API is running!"}

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(customers.router, prefix="/customers", tags=["Customers"])
app.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
app.include_router(invoices.router, prefix="/invoices", tags=["Invoices"])
