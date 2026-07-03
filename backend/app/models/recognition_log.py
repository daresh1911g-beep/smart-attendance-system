from __future__ import annotations

from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin
from app.models.camera import Camera


class RecognitionLog(Base, AuditMixin):
    __tablename__ = "recognition_logs"

    face_profile_id = Column(UUID(as_uuid=True), ForeignKey("face_profiles.id", ondelete="CASCADE"), nullable=False, index=True)
    camera_id = Column(UUID(as_uuid=True), ForeignKey("cameras.id", ondelete="SET NULL"), nullable=True, index=True)
    detected_at = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    similarity_score = Column(Float, nullable=False)
    notes = Column(String(512), nullable=True)

    face_profile: Mapped["FaceProfile"] = relationship("FaceProfile", back_populates="recognition_logs", lazy="selectin")
    camera: Mapped[Camera | None] = relationship("Camera", lazy="selectin")
