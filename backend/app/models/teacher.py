from __future__ import annotations

from sqlalchemy import Column, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin
from app.models.department import Department


class Teacher(Base, AuditMixin):
    __tablename__ = "teachers"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id", ondelete="SET NULL"), nullable=True)
    employee_number = Column(String(64), nullable=False, unique=True, index=True)
    qualification = Column(String(128), nullable=True)
    bio = Column(Text, nullable=True)

    user: Mapped["User"] = relationship("User", lazy="joined")
    department: Mapped[Department | None] = relationship("Department", back_populates="teachers", lazy="selectin")
    classes: Mapped[list["AcademicClass"]] = relationship("AcademicClass", back_populates="teacher", lazy="selectin")

    __table_args__ = (
        UniqueConstraint("employee_number", name="uq_teacher_employee_number"),
    )
