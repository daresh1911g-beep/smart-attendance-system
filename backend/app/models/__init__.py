from .academic_class import AcademicClass
from .audit_log import AuditLog
from .camera import Camera
from .camera_assignment import CameraAssignment
from .classroom import Classroom
from .course import Course
from .department import Department
from .face_embedding import FaceEmbedding
from .face_profile import FaceProfile
from .identity import Identity
from .notification import Notification
from .permission import Permission
from .role import Role
from .role_permission import RolePermission
from .seat import Seat
from .seat_assignment import SeatAssignment
from .student import Student
from .student_enrollment import StudentEnrollment
from .subject import Subject
from .system_setting import SystemSetting
from .timetable import Timetable
from .attendance import Attendance
from .attendance_record import AttendanceRecord
from .attendance_session import AttendanceSession
from .teacher import Teacher
from .user import User

__all__ = [
	"AcademicClass",
	"AuditLog",
	"Camera",
	"CameraAssignment",
	"Classroom",
	"Course",
	"Department",
	"FaceEmbedding",
	"FaceProfile",
	"Identity",
	"Notification",
	"Permission",
	"Role",
	"RolePermission",
	"Seat",
	"SeatAssignment",
	"Student",
	"StudentEnrollment",
	"Subject",
	"SystemSetting",
	"Timetable",
	"Attendance",
	"AttendanceRecord",
	"AttendanceSession",
	"Teacher",
	"User",
]
