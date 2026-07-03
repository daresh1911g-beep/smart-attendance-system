from __future__ import annotations

from sqlalchemy import Column, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin
from app.models.department import Department


class Course(Base, AuditMixin):
    __tablename__ = "courses"

    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id", ondelete="SET NULL"), nullable=True, index=True)
    code = Column(String(64), nullable=False, unique=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    credit_hours = Column(Integer, nullable=False, default=3)

    department: Mapped[Department | None] = relationship("Department", back_populates="courses", lazy="selectin")
    subjects: Mapped[list["Subject"]] = relationship(
        "Subject",
        back_populates="course",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    classes: Mapped[list["AcademicClass"]] = relationship(
        "AcademicClass",
        back_populates="course",
        lazy="selectin",
    )

    __table_args__ = (
        UniqueConstraint("code", name="uq_course_code"),
    )
