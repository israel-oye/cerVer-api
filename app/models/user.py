import enum

from sqlalchemy import Integer, String, Enum
from sqlalchemy.orm import mapped_column, Mapped

from .base import Base, TimestampMixin


class SubscriptionPlan(enum.Enum):
    FREE = "Free"
    PRO = "Pro"
    ENTERPRISE = "Enterprise"


class UserRole(enum.Enum):
    ADMIN = "admin"
    ORGANIZATION = "organization"


class UserStatus(enum.Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    REACTIVATED = "reactivated"


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255))
    role: Mapped[UserRole] = mapped_column(Enum(UserStatus, name="role_enum"))
    status: Mapped[UserStatus] = mapped_column(
        Enum(UserStatus, name="status_enum"), default=UserStatus.ACTIVE
    )
    subscription_plan: Mapped[SubscriptionPlan] = mapped_column(
        Enum(SubscriptionPlan, name="subscription_plan_enum"),
        default=SubscriptionPlan.FREE,
        nullable=False,
    )
