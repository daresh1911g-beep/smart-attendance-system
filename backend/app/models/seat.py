from __future__ import annotations

from sqlalchemy import Column, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Seat(Base, AuditMixin):
    __tablename__ = "seats"

    classroom_id = Column(UUID(as_uuid=True), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    row_label = Column(String(16), nullable=False)
    column_label = Column(String(16), nullable=False)
    seat_number = Column(Integer, nullable=False)

    classroom: Mapped["Classroom"] = relationship("Classroom", back_populates="seats", lazy="selectin")
    assignments: Mapped[list["SeatAssignment"]] = relationship(
        "SeatAssignment",
        back_populates="seat",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    __table_args__ = (
        UniqueConstraint("classroom_id", "row_label", "column_label", name="uq_seat_location"),
    )
