# Build a router with these endpoints:
# POST /notes — Create a note (persists to database)
# GET /notes — List notes with optional category filter and is_pinned filter
# GET /notes/{note_id} — Get a specific note
# DELETE /notes/{note_id} — Delete a note

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.notes import Note
from app.schemas.notes import NoteCreate, NoteResponse

router = APIRouter(prefix="/notes", tags=["Notes"])

@router.post("/", response_model=NoteResponse, status_code=201)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    """Create a new note in the database"""
    db_note = Note(
        title=note.title,
        content=note.content,
        category=note.category,
        is_pinned=note.is_pinned
    )
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

@router.get("/", response_model=list[NoteResponse])
def list_notes(
    category: Optional[str] = None,
    is_pinned: Optional[bool] = None, 
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):

    query = db.query(Note)
    if category is not None:
        query = query.filter(Note.category == category)
    if is_pinned is not None:
        query = query.filter(Note.is_pinned == is_pinned)
    notes = query.offset(skip).limit(limit).all()
    return notes

@router.get("/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):
    """Get a specific note by ID"""
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

@router.delete("/{note_id}", response_model=NoteResponse)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    """Delete a note by ID"""
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()
    return note


