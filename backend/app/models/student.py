from __future__ import annotations

from sqlalchemy import Column, DateTime, ForeignKey, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Student(Base, AuditMixin):
    __tablename__ = "students"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    student_number = Column(String(64), nullable=False, unique=True, index=True)
    enrollment_date = Column(DateTime(timezone=True), nullable=False)
    major = Column(String(128), nullable=True)
    grade_level = Column(String(64), nullable=True)

    user: Mapped["User"] = relationship("User", lazy="joined")
    enrollments: Mapped[list["StudentEnrollment"]] = relationship(
        "StudentEnrollment",
        back_populates="student",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    __table_args__ = (
        UniqueConstraint("student_number", name="uq_student_number"),
    )
