"""Data-access layer: all database operations for SupportTicket."""
from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas
from app.exceptions import EmptyUpdateError, ResourceNotFoundError

RESOURCE = "Ticket"


def create_record(db: Session, payload: schemas.SupportTicketCreate) -> models.SupportTicket:
    record = models.SupportTicket(**payload.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[models.SupportTicket]:
    stmt = select(models.SupportTicket).order_by(models.SupportTicket.id).offset(skip).limit(limit)
    return list(db.scalars(stmt).all())


def get_by_id(db: Session, record_id: int) -> models.SupportTicket:
    record = db.get(models.SupportTicket, record_id)
    if record is None:
        raise ResourceNotFoundError(RESOURCE, record_id)
    return record


def update_record(db: Session, record_id: int, payload: schemas.SupportTicketUpdate) -> models.SupportTicket:
    record = get_by_id(db, record_id)
    changes = payload.model_dump(exclude_unset=True)
    if not changes:
        raise EmptyUpdateError()
    for key, value in changes.items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return record


def delete_record(db: Session, record_id: int) -> None:
    record = get_by_id(db, record_id)
    db.delete(record)
    db.commit()


def get_high_priority_tickets(db: Session) -> List[models.SupportTicket]:
    """Retrieve all tickets having High priority."""
    stmt = select(models.SupportTicket).where(models.SupportTicket.priority == schemas.Priority.HIGH.value).order_by(models.SupportTicket.id)
    return list(db.scalars(stmt).all())
