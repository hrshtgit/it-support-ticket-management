"""Pydantic schemas: request validation and response serialization."""
from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class Priority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class TicketStatus(str, Enum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"


class SupportTicketBase(BaseModel):
    model_config = ConfigDict(use_enum_values=True, str_strip_whitespace=True)

    employee_name: str = Field(..., min_length=2, max_length=100, examples=['Karan Verma'])
    employee_email: str = Field(..., min_length=5, max_length=120, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", examples=['karan.verma@company.com'])
    department: str = Field(..., min_length=2, max_length=60, examples=['Finance'])
    issue_title: str = Field(..., min_length=3, max_length=150, examples=['Laptop not connecting to VPN'])
    description: Optional[str] = Field(default=None, max_length=2000, examples=['VPN client throws error 809 since this morning.'])
    priority: Priority = Field(..., examples=['High'])
    status: TicketStatus = Field(default=TicketStatus.OPEN, examples=['Open'])
    assigned_to: Optional[str] = Field(default=None, max_length=100, examples=['IT Helpdesk L1'])


class SupportTicketCreate(SupportTicketBase):
    """Payload for creating a record."""


class SupportTicketUpdate(BaseModel):
    """Payload for partial update — every field optional, same validation rules."""

    model_config = ConfigDict(use_enum_values=True, str_strip_whitespace=True)

    employee_name: Optional[str] = Field(default=None, min_length=2, max_length=100, examples=['Karan Verma'])
    employee_email: Optional[str] = Field(default=None, min_length=5, max_length=120, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", examples=['karan.verma@company.com'])
    department: Optional[str] = Field(default=None, min_length=2, max_length=60, examples=['Finance'])
    issue_title: Optional[str] = Field(default=None, min_length=3, max_length=150, examples=['Laptop not connecting to VPN'])
    description: Optional[str] = Field(default=None, max_length=2000, examples=['VPN client throws error 809 since this morning.'])
    priority: Optional[Priority] = Field(default=None, examples=['High'])
    status: Optional[TicketStatus] = Field(default=None, examples=['Open'])
    assigned_to: Optional[str] = Field(default=None, max_length=100, examples=['IT Helpdesk L1'])


class SupportTicketResponse(SupportTicketBase):
    model_config = ConfigDict(from_attributes=True, use_enum_values=True)

    id: int
    created_at: datetime
    updated_at: datetime


class Message(BaseModel):
    message: str
