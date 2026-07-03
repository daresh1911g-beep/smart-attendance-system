from __future__ import annotations

from sqlalchemy import Boolean, Column, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class CameraAssignment(Base, AuditMixin):
    __tablename__ = "camera_assignments"

    camera_id = Column(UUID(as_uuid=True), ForeignKey("cameras.id", ondelete="CASCADE"), nullable=False, index=True)
    classroom_id = Column(UUID(as_uuid=True), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    active = Column(Boolean, nullable=False, default=True)

    camera: Mapped["Camera"] = relationship("Camera", back_populates="assignments", lazy="selectin")
    classroom: Mapped["Classroom"] = relationship("Classroom", back_populates="camera_assignments", lazy="selectin")

    __table_args__ = (
        UniqueConstraint("camera_id", "classroom_id", name="uq_camera_assignment"),
    )
