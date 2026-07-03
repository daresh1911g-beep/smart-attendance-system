from __future__ import annotations

import uuid
from sqlalchemy import Column, ForeignKey, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Identity(Base, AuditMixin):
    __tablename__ = "identities"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    provider = Column(String(64), nullable=False)
    provider_id = Column(String(255), nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="identities", lazy="joined")

    __table_args__ = (
        UniqueConstraint("provider", "provider_id", name="uq_identity_provider_provider_id"),
    )
