from pydantic import BaseModel, EmailStr, ConfigDict, field_validator, Field
from datetime import datetime
from app.models.user import UserRole
import re

class UserBase(BaseModel):
    email: EmailStr = Field(..., example="admin@acmehvac.com", description="The user's corporate email address")
    full_name: str = Field(..., example="Jane Doe", description="The user's full name")
    role: UserRole = Field(..., example="admin", description="Role determines permissions: admin or dispatcher")
    tenant_id: int = Field(..., example=1, description="ID of the company this user belongs to")

class UserCreate(UserBase):
    password: str = Field(..., example="SecurePass123!", description="Must be 8+ characters, with uppercase, lowercase, and numbers")

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not re.search(r"[A-Z]", v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not re.search(r"[a-z]", v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not re.search(r"[0-9]", v):
            raise ValueError('Password must contain at least one number')
        return v

class RegisterRequest(BaseModel):
    company_name: str = Field(..., example="Acme Plumbing")
    full_name: str = Field(..., example="Jane Doe")
    email: EmailStr = Field(..., example="jane@acme.com")
    password: str = Field(..., example="SecurePass123!")

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not re.search(r"[A-Z]", v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not re.search(r"[a-z]", v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not re.search(r"[0-9]", v):
            raise ValueError('Password must contain at least one number')
        if not re.search(r"[\W_]", v):
            raise ValueError('Password must contain at least one symbol')
        return v

class UserLogin(BaseModel):
    email: EmailStr = Field(..., example="admin@acmehvac.com")
    password: str = Field(..., example="SecurePass123!")

class Token(BaseModel):
    access_token: str = Field(..., example="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...")
    token_type: str = Field(..., example="bearer")

class UserResponse(UserBase):
    id: int = Field(..., example=42)

    model_config = ConfigDict(from_attributes=True)
