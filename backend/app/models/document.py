from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    filepath = Column(String, nullable=False)
    status = Column(String, default="queued")  # queued, extracting_text, generating_summary, generating_keypoints, completed, failed

    summary = Column(Text, nullable=True)
    key_points = Column(JSON, nullable=True)
    keywords = Column(JSON, nullable=True)
    important_dates = Column(JSON, nullable=True)
    people_mentioned = Column(JSON, nullable=True)
    extracted_text = Column(Text, nullable=True)

    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())