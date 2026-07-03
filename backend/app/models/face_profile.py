from __future__ import annotations

from sqlalchemy import Boolean, Column, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class FaceProfile(Base, AuditMixin):
    __tablename__ = "face_profiles"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(128), nullable=False)
    description = Column(Text, nullable=True)
    is_primary = Column(Boolean, nullable=False, default=False)

    user: Mapped["User"] = relationship("User", back_populates="face_profiles", lazy="selectin")
    embeddings: Mapped[list["FaceEmbedding"]] = relationship(
        "FaceEmbedding",
        back_populates="profile",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    recognition_logs: Mapped[list["RecognitionLog"]] = relationship(
        "RecognitionLog",
        back_populates="face_profile",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    __table_args__ = (
        UniqueConstraint("user_id", "name", name="uq_face_profile_user_name"),
    )
