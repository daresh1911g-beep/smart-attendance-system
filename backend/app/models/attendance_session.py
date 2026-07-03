from __future__ import annotations

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class AttendanceSession(Base, AuditMixin):
    __tablename__ = "attendance_sessions"

    attendance_id = Column(UUID(as_uuid=True), ForeignKey("attendance.id", ondelete="CASCADE"), nullable=False, index=True)
    academic_class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id", ondelete="CASCADE"), nullable=False, index=True)
    session_date = Column(DateTime(timezone=True), nullable=False)
    start_time = Column(String(10), nullable=False)
    end_time = Column(String(10), nullable=False)
    location = Column(String(255), nullable=True)

    attendance: Mapped["Attendance"] = relationship("Attendance", back_populates="sessions", lazy="selectin")
    academic_class: Mapped["AcademicClass"] = relationship("AcademicClass", lazy="selectin")
    records: Mapped[list["AttendanceRecord"]] = relationship(
        "AttendanceRecord",
        back_populates="session",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    __table_args__ = (
        UniqueConstraint("attendance_id", "session_date", name="uq_attendance_session_date"),
    )
