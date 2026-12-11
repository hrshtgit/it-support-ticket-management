"""Application entry point."""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.exceptions import register_exception_handlers
from app.routers import tickets


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="IT Support Ticket Management System",
    description="An IT department requires an application to track employee technical issues and their resolution status.",
    version="1.0.0",
    lifespan=lifespan,
)

register_exception_handlers(app)
app.include_router(tickets.router)


@app.get("/", tags=["Health"])
def health():
    return {"status": "ok", "service": "IT Support Ticket Management System", "docs": "/docs"}
