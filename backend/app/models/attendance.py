from __future__ import annotations

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Attendance(Base, AuditMixin):
    __tablename__ = "attendance"

    academic_class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id", ondelete="CASCADE"), nullable=False, index=True)
    period_name = Column(String(128), nullable=False)
    start_date = Column(DateTime(timezone=True), nullable=False)
    end_date = Column(DateTime(timezone=True), nullable=True)
    status = Column(String(64), nullable=False, default="draft")

    academic_class: Mapped["AcademicClass"] = relationship("AcademicClass", lazy="selectin")
    sessions: Mapped[list["AttendanceSession"]] = relationship(
        "AttendanceSession",
        back_populates="attendance",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    __table_args__ = (
        UniqueConstraint("academic_class_id", "period_name", name="uq_attendance_class_period"),
    )
