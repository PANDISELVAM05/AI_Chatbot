from sqlalchemy import (
    Column,
    Integer,
    BigInteger,
    String,
    Text,
    DateTime,
    ForeignKey
)
from sqlalchemy.sql import func
from app.database.connection import Base


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id = Column(
        BigInteger,
        ForeignKey("users.user_id")
    )

    action = Column(
        String(255)
    )

    description = Column(
        Text
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )