from datetime import datetime, timezone
from uuid import UUID, uuid4

from sqlalchemy import String, DateTime, Uuid, Text, JSON, Float, Enum as SQLEnum
from sqlalchemy.orm import mapped_column, Mapped, relationship

from model import Base
from enums import SourceType
from .user import User


class FoodAnalysis(Base):
    __tablename__ = "food_analysis"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, index=True, default=uuid4)
    dish_name: Mapped[str] = mapped_column(String(255))
    estimated_total_weight_grams: Mapped[float] = mapped_column(Float)
    ingredients: Mapped[dict] = mapped_column(JSON)
    total_nutritional_info: Mapped[dict] = mapped_column(JSON)
    health_recommendations: Mapped[str] = mapped_column(Text, nullable=True)
    possible_allergens: Mapped[list] = mapped_column(JSON, nullable=True)
    source_type: Mapped[SourceType] = mapped_column(
        SQLEnum(
            SourceType,
            name="source_type",
            values_callable=lambda obj: [e.value for e in obj]
        ),
        default=SourceType.MANUAL,
        nullable=False)
    user_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)

    user: Mapped[User] = relationship("User", back_populates="food_analyses")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now(timezone.utc), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
