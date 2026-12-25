from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: str
    created_at: datetime
    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ItemCreate(BaseModel):
    type: Literal["lost", "found"]
    title: str = Field(min_length=2, max_length=150)
    description: str = Field(min_length=5)
    category: str = Field(min_length=2, max_length=80)
    location_label: str = Field(min_length=2, max_length=150)
    lat: Optional[float] = None
    lng: Optional[float] = None
    image_url: Optional[str] = None

class ItemStatusUpdate(BaseModel):
    status: Literal["open", "claimed", "resolved"]

class ItemOut(BaseModel):
    id: int
    reporter_id: int
    type: str
    title: str
    description: str
    category: str
    location_label: str
    lat: Optional[float]
    lng: Optional[float]
    image_url: Optional[str]
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}

class ClaimCreate(BaseModel):
    proof_note: str = Field(min_length=5)

class ClaimReview(BaseModel):
    status: Literal["approved", "rejected"]

class ClaimOut(BaseModel):
    id: int
    item_id: int
    claimant_id: int
    proof_note: str
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}
