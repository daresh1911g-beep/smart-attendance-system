from .base import BaseRepository
from .department import DepartmentRepository
from .face_embedding import FaceEmbeddingRepository
from .identity import IdentityRepository
from .permission import PermissionRepository
from .role import RoleRepository
from .teacher import TeacherRepository
from .user import UserRepository

__all__ = [
    "BaseRepository",
    "DepartmentRepository",
    "FaceEmbeddingRepository",
    "IdentityRepository",
    "PermissionRepository",
    "RoleRepository",
    "TeacherRepository",
    "UserRepository",
]
