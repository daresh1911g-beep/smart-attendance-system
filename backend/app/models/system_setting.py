from __future__ import annotations

from sqlalchemy import Boolean, Column, JSON, String, UniqueConstraint
from sqlalchemy.orm import Mapped

from app.db.base import Base
from app.models.mixins import AuditMixin


class SystemSetting(Base, AuditMixin):
    __tablename__ = "system_settings"

    key = Column(String(128), nullable=False, unique=True, index=True)
    value = Column(JSON, nullable=False)
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)

    __table_args__ = (
        UniqueConstraint("key", name="uq_system_setting_key"),
    )
