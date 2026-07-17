from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.dependencies import get_db
from app.schemas.user import RegisterRequest, UserResponse, UserLogin, Token
from app.models.user import User, UserRole
from app.models.tenant import Tenant
from app.core.security import get_password_hash, verify_password, create_access_token

router = APIRouter()

@router.post("/login", response_model=Token)
def login(user_credentials: UserLogin, db: Session = Depends(get_db)):
    
    user = db.query(User).filter(User.email == user_credentials.email).first()
    if not user:
        raise HTTPException(status_code=403, detail="Invalid Credentials")
        
    if not verify_password(user_credentials.password, user.hashed_password):
        raise HTTPException(status_code=403, detail="Invalid Credentials")
        
    access_token = create_access_token(data={"user_id": user.id})
    
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/register", response_model=UserResponse)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    
    existing_user = db.query(User).filter(User.email == payload.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_tenant = Tenant(name=payload.company_name)
    db.add(new_tenant)
    db.commit()
    db.refresh(new_tenant)

    hashed_pw = get_password_hash(payload.password)

    new_user = User(
        email=payload.email,
        full_name=payload.full_name,
        hashed_password=hashed_pw,
        role=UserRole.admin,
        tenant_id=new_tenant.id
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
