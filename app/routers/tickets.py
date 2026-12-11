"""REST endpoints for SupportTicket."""
from typing import List

from fastapi import APIRouter, Depends, Path, Query, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/tickets", tags=["IT Support Ticket Management"])


@router.post("", response_model=schemas.SupportTicketResponse, status_code=status.HTTP_201_CREATED)
def create(payload: schemas.SupportTicketCreate, db: Session = Depends(get_db)):
    """Create a new record."""
    return crud.create_record(db, payload)


@router.get("", response_model=List[schemas.SupportTicketResponse])
def list_all(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    """List all records with pagination."""
    return crud.get_all(db, skip, limit)


# Declared before /{record_id} so the static path is matched first.
@router.get("/high-priority", response_model=List[schemas.SupportTicketResponse])
def get_high_priority_tickets(db: Session = Depends(get_db)):
    """Retrieve all tickets having High priority."""
    return crud.get_high_priority_tickets(db)


@router.get("/{record_id}", response_model=schemas.SupportTicketResponse)
def get_one(record_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Get a single record. Returns 404 for an invalid ticket ID."""
    return crud.get_by_id(db, record_id)


@router.put("/{record_id}", response_model=schemas.SupportTicketResponse)
def update(payload: schemas.SupportTicketUpdate, record_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Update one or more fields of a record."""
    return crud.update_record(db, record_id, payload)


@router.delete("/{record_id}", response_model=schemas.Message)
def delete(record_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Delete a record."""
    crud.delete_record(db, record_id)
    return {"message": f"Ticket {record_id} deleted successfully"}
