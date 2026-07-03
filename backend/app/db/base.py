from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):  # type: ignore[misc]
    pass


# Import model modules so that metadata is populated for Alembic autogeneration
from app.models import (
    academic_class,
    audit_log,
    camera,
    camera_assignment,
    classroom,
    course,
    department,
    face_embedding,
    face_profile,
    identity,
    notification,
    permission,
    role,
    role_permission,
    seat,
    seat_assignment,
    student,
    student_enrollment,
    subject,
    system_setting,
    timetable,
    attendance,
    attendance_record,
    attendance_session,
    teacher,
    user,
)  # noqa: F401
