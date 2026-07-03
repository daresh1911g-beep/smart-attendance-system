from __future__ import annotations

from typing import Any

from pgvector.sqlalchemy import Vector
from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin
from app.models.face_profile import FaceProfile


class FaceEmbedding(Base, AuditMixin):
    __tablename__ = "face_embeddings"

    profile_id = Column(
        UUID(as_uuid=True), ForeignKey("face_profiles.id", ondelete="CASCADE"), nullable=False
    )
    embedding: Any = Column(Vector(512), nullable=False)
    
    profile: Mapped[FaceProfile] = relationship(
        "FaceProfile",
        back_populates="embeddings",
        lazy="joined",
    )
