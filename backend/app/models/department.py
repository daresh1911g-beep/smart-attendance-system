from __future__ import annotations

from sqlalchemy import Column, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Department(Base, AuditMixin):
    __tablename__ = "departments"

    name = Column(String(128), nullable=False, unique=True, index=True)
    code = Column(String(32), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)

    teachers: Mapped[list["Teacher"]] = relationship(
        "Teacher",
        back_populates="department",
        lazy="selectin",
    )
    courses: Mapped[list["Course"]] = relationship(
        "Course",
        back_populates="department",
        lazy="selectin",
    )

    __table_args__ = (
        UniqueConstraint("name", name="uq_department_name"),
        UniqueConstraint("code", name="uq_department_code"),
    )
