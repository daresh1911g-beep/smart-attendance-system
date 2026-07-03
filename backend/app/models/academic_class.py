from __future__ import annotations

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin
from app.models.course import Course
from app.models.subject import Subject
from app.models.classroom import Classroom
from app.models.teacher import Teacher


class AcademicClass(Base, AuditMixin):
    __tablename__ = "classes"

    course_id = Column(UUID(as_uuid=True), ForeignKey("courses.id", ondelete="SET NULL"), nullable=True, index=True)
    subject_id = Column(UUID(as_uuid=True), ForeignKey("subjects.id", ondelete="SET NULL"), nullable=True, index=True)
    classroom_id = Column(UUID(as_uuid=True), ForeignKey("classrooms.id", ondelete="SET NULL"), nullable=True, index=True)
    teacher_id = Column(UUID(as_uuid=True), ForeignKey("teachers.id", ondelete="SET NULL"), nullable=True, index=True)
    name = Column(String(128), nullable=False, index=True)
    schedule_start = Column(DateTime(timezone=True), nullable=True)
    schedule_end = Column(DateTime(timezone=True), nullable=True)
    capacity = Column(Integer, nullable=False, default=30)
    description = Column(Text, nullable=True)

    course: Mapped[Course | None] = relationship("Course", back_populates="classes", lazy="selectin")
    subject: Mapped[Subject | None] = relationship("Subject", back_populates="classes", lazy="selectin")
    classroom: Mapped[Classroom | None] = relationship("Classroom", back_populates="classes", lazy="selectin")
    teacher: Mapped[Teacher | None] = relationship("Teacher", back_populates="classes", lazy="selectin")
    timetables: Mapped[list["Timetable"]] = relationship(
        "Timetable",
        back_populates="academic_class",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    enrollments: Mapped[list["StudentEnrollment"]] = relationship(
        "StudentEnrollment",
        back_populates="academic_class",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    attendance_records: Mapped[list["AttendanceRecord"]] = relationship(
        "AttendanceRecord",
        back_populates="academic_class",
        lazy="selectin",
    )

    __table_args__ = (
        UniqueConstraint("course_id", "subject_id", "name", name="uq_class_course_subject_name"),
    )
