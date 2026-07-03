from __future__ import annotations

from sqlalchemy import Column, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Camera(Base, AuditMixin):
    __tablename__ = "cameras"

    name = Column(String(128), nullable=False, unique=True, index=True)
    model = Column(String(128), nullable=True)
    location = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    stream_url = Column(String(512), nullable=True)

    assignments: Mapped[list["CameraAssignment"]] = relationship(
        "CameraAssignment",
        back_populates="camera",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    recognition_logs: Mapped[list["RecognitionLog"]] = relationship(
        "RecognitionLog",
        back_populates="camera",
        lazy="selectin",
    )

    __table_args__ = (
        UniqueConstraint("name", name="uq_camera_name"),
    )
