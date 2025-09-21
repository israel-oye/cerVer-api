from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr

from ..models.user import UserRole, UserStatus, SubscriptionPlan


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    password: str
    role: Optional[UserRole] = UserRole.ORGANIZATION
    status: Optional[UserStatus] = UserStatus.ACTIVE
    subscription_plan: Optional[SubscriptionPlan] = SubscriptionPlan.FREE


class UserUpdate(UserBase):
    name: Optional[str] = None
    role: Optional[UserRole] = None
    status: Optional[UserStatus] = None
    subscription_plan: Optional[SubscriptionPlan] = None


class UserOut(UserBase):
    id: int
    role: UserRole
    status: UserStatus
    subscription_plan: SubscriptionPlan
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        use_enum_values = True
