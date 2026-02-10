from datetime import datetime
from sqlalchemy import String, DateTime, Boolean, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Enterprise(Base):
    __tablename__ = "enterprises"

    __table_args__ = (
        UniqueConstraint("siren", name="uq_enterprise_siren"),
        UniqueConstraint("siret", name="uq_enterprise_siret"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    siren: Mapped[str] = mapped_column(String(9), unique=True, nullable=False)
    siret: Mapped[str] = mapped_column(String(14), unique=True, nullable=False)
    vat_number: Mapped[str] = mapped_column(String(20), unique=True, nullable=True)
    
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    address: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    country: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        default="France"
    )

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.now(),
        onupdate=datetime.now(),
    )
