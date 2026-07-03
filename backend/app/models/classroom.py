from __future__ import annotations

from sqlalchemy import Column, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Classroom(Base, AuditMixin):
    __tablename__ = "classrooms"

    name = Column(String(128), nullable=False, unique=True, index=True)
    capacity = Column(Integer, nullable=False)
    location = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)

    classes: Mapped[list["AcademicClass"]] = relationship(
        "AcademicClass",
        back_populates="classroom",
        lazy="selectin",
    )
    seats: Mapped[list["Seat"]] = relationship(
        "Seat",
        back_populates="classroom",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    camera_assignments: Mapped[list["CameraAssignment"]] = relationship(
        "CameraAssignment",
        back_populates="classroom",
        lazy="selectin",
    )

    __table_args__ = (
        UniqueConstraint("name", name="uq_classroom_name"),
    )
