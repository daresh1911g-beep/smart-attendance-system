from __future__ import annotations

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class SeatAssignment(Base, AuditMixin):
    __tablename__ = "seat_assignments"

    seat_id = Column(UUID(as_uuid=True), ForeignKey("seats.id", ondelete="CASCADE"), nullable=False, index=True)
    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    academic_class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id", ondelete="CASCADE"), nullable=False, index=True)
    assigned_at = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)

    seat: Mapped["Seat"] = relationship("Seat", back_populates="assignments", lazy="selectin")
    student: Mapped["Student"] = relationship("Student", lazy="selectin")
    academic_class: Mapped["AcademicClass"] = relationship("AcademicClass", lazy="selectin")

    __table_args__ = (
        UniqueConstraint("seat_id", "academic_class_id", name="uq_seat_assignment"),
    )
