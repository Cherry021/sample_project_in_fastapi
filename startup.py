from contextlib import asynccontextmanager

from fastapi import FastAPI

import src.models.book  # registers Book model with SQLAlchemy metadata
from src.config.db import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()
    print("Shutting down...")