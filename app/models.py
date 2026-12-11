"""SQLAlchemy ORM model."""
from sqlalchemy import Column, DateTime, Integer, String, Text, func

from app.database import Base


class SupportTicket(Base):
    __tablename__ = "support_tickets"

    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String(100), nullable=False)
    employee_email = Column(String(120), nullable=False)
    department = Column(String(60), nullable=False, index=True)
    issue_title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(String(10), nullable=False, index=True)
    status = Column(String(20), nullable=False, index=True)
    assigned_to = Column(String(100), nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self) -> str:
        return f"<SupportTicket id={self.id}>"
