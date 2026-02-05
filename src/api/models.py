import enum
from sqlalchemy import Column, Integer, String, Enum as SAEnum
from .database import Base

class DocumentStatus(enum.Enum):
    pending = "pending"
    processing = "processing"
    done = "done"
    error = "error"

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String)
    status = Column(SAEnum(DocumentStatus), default=DocumentStatus.pending)
