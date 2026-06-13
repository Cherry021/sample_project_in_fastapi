from fastapi import FastAPI

from src.controller.book_controller import router as book_router
from startup import lifespan

app = FastAPI(title="Book Store", lifespan=lifespan)

app.include_router(book_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "Welcome to the Book API"}


