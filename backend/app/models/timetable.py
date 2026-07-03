from __future__ import annotations

from datetime import time
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Timetable(Base, AuditMixin):
    __tablename__ = "timetables"

    academic_class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id", ondelete="CASCADE"), nullable=False, index=True)
    day_of_week = Column(Integer, nullable=False)
    start_time = Column(String(10), nullable=False)
    end_time = Column(String(10), nullable=False)
    location = Column(String(255), nullable=True)

    academic_class: Mapped["AcademicClass"] = relationship("AcademicClass", back_populates="timetables", lazy="selectin")

    __table_args__ = (
        UniqueConstraint("academic_class_id", "day_of_week", "start_time", name="uq_timetable_slot"),
    )
