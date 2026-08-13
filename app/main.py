from fastapi import FastAPI
from app.database import engine, Base
from app.models import notes as note_model  # Import so Base registers the model
from app.routers import notes

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Persistent Notes API")
app.include_router(notes.router)
