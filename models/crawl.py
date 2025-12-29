from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import declarative_base

from models.base import Base

class Crawl(Base):
    __tablename__ = "crawls"

    id = Column(Integer, primary_key=True, index=True)

    domain = Column(String(255), unique=True, index=True)

    raw_data = Column(Text, nullable=False)
    # cleaned_content = Column(Text, nullable=True)

    status = Column(String(50), default="success")  # success | failed

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )