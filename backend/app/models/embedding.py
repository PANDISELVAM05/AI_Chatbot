from sqlalchemy import (
    Column,
    Integer,
    Text,
    DateTime,
    ForeignKey
)
from sqlalchemy.sql import func
from app.database.connection import Base


class Embedding(Base):

    __tablename__ = "embeddings"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    chunk_id = Column(
        Integer,
        ForeignKey(
            "document_chunks.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    embedding_vector = Column(
        Text
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )