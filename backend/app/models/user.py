
from sqlalchemy import Column, BigInteger, String, DateTime
from sqlalchemy import func

from app.database.connection import Base


class User(Base):

    __tablename__ = "users"

    user_id = Column(BigInteger, primary_key=True, autoincrement=True)

    username = Column(String(100), nullable=False)

    email = Column(String(150), unique=True, nullable=False)

    password = Column(String(255), nullable=False)

    role = Column(String(50), default="USER")

    status = Column(String(20), default="ACTIVE")

    created_date = Column(DateTime, server_default=func.now())

    updated_date = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )


