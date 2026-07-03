from __future__ import annotations

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class StudentEnrollment(Base, AuditMixin):
    __tablename__ = "student_enrollments"

    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    academic_class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id", ondelete="CASCADE"), nullable=False, index=True)
    enrollment_date = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    status = Column(String(64), nullable=False, default="active")

    student: Mapped["Student"] = relationship("Student", back_populates="enrollments", lazy="selectin")
    academic_class: Mapped["AcademicClass"] = relationship("AcademicClass", back_populates="enrollments", lazy="selectin")

    __table_args__ = (
        UniqueConstraint("student_id", "academic_class_id", name="uq_student_enrollment"),
    )
