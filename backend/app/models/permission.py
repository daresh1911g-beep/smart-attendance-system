from __future__ import annotations

from sqlalchemy import Column, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Permission(Base, AuditMixin):
    __tablename__ = "permissions"

    name = Column(String(128), nullable=False, unique=True, index=True)
    action = Column(String(64), nullable=False)
    resource = Column(String(128), nullable=False)
    description = Column(Text, nullable=True)

    roles: Mapped[list["Role"]] = relationship(
        "Role",
        secondary="role_permissions",
        back_populates="permissions",
        lazy="selectin",
    )

    __table_args__ = (
        UniqueConstraint("name", name="uq_permission_name"),
    )
