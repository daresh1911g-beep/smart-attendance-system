from __future__ import annotations

from sqlalchemy import Column, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin
from app.models.course import Course


class Subject(Base, AuditMixin):
    __tablename__ = "subjects"

    course_id = Column(UUID(as_uuid=True), ForeignKey("courses.id", ondelete="CASCADE"), nullable=False, index=True)
    code = Column(String(64), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    course: Mapped[Course] = relationship("Course", back_populates="subjects", lazy="selectin")
    classes: Mapped[list["AcademicClass"]] = relationship(
        "AcademicClass",
        back_populates="subject",
        lazy="selectin",
    )

    __table_args__ = (
        UniqueConstraint("course_id", "code", name="uq_subject_course_code"),
    )
