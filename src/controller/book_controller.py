from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.config.db import get_db
from src.core.schemas import Book, BookCreate
from src.services.book_service import create_book as create_book_service
from src.services.book_service import delete_book as delete_book_service
from src.services.book_service import get_books as get_books_service
from src.services.book_service import update_book as update_book_service

router = APIRouter()


@router.post("/create/books/", response_model=Book)
async def create_book(book: BookCreate, db: AsyncSession = Depends(get_db)):
    try:
        return await create_book_service(book, db)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/books/", response_model=list[Book])
async def get_books(db: AsyncSession = Depends(get_db)):
    try:
        return await get_books_service(db)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/update/book/{book_id}/", response_model=Book)
async def update_book_route(book_id: int, book: BookCreate, db: AsyncSession = Depends(get_db)):
    try:
        return await update_book_service(book_id, book, db)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/delete/{book_id}/")
async def delete_book_route(book_id: int, db: AsyncSession = Depends(get_db)):
    try:
        return await delete_book_service(book_id, db)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))