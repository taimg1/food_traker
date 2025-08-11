from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import String, DateTime, Enum as SQLEnum, Uuid, Text
from sqlalchemy.orm import mapped_column, Mapped

from enums import GenderEnum, ActivityLevelEnum
from model import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, index=True)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(Text)
    is_active: Mapped[bool] = mapped_column(default=True)
    is_superuser: Mapped[bool] = mapped_column(default=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    weight: Mapped[float] = mapped_column(default=0.0)
    height: Mapped[float] = mapped_column(default=0.0)
    age: Mapped[int] = mapped_column(default=0)
    gender: Mapped[str] = mapped_column(
        SQLEnum(
            GenderEnum,
            name="gender",
            values_callable=lambda obj: [e.value for e in obj],
        ),
        default=GenderEnum.MALE,
        nullable=False
    )
    activity_level: Mapped[str] = mapped_column(
        SQLEnum(
            ActivityLevelEnum,
            name="activity_level",
            values_callable=lambda obj: [e.value for e in obj],
        ),
        default=ActivityLevelEnum.SEDENTARY,
        nullable=False
    )
    target_weight: Mapped[float] = mapped_column(default=0.0)
