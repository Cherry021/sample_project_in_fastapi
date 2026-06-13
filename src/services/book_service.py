from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.schemas import BookCreate
from src.models.book import Book


async def create_book(data: BookCreate, db: AsyncSession):
    book = Book(**data.model_dump())
    db.add(book)
    await db.commit()
    await db.refresh(book)
    return book


async def get_books(db: AsyncSession):
    result = await db.execute(select(Book))
    return result.scalars().all()


async def update_book(book_id: int, data: BookCreate, db: AsyncSession):
    result = await db.execute(select(Book).where(Book.id == book_id))
    book = result.scalar_one_or_none()
    if book is None:
        raise Exception(f"Book with id {book_id} not found")

    for key, value in data.model_dump().items():
        setattr(book, key, value)

    await db.commit()
    await db.refresh(book)
    return book


async def delete_book(book_id: int, db: AsyncSession):
    result = await db.execute(select(Book).where(Book.id == book_id))
    book = result.scalar_one_or_none()
    if book is None:
        raise Exception(f"Book with id {book_id} not found")

    await db.delete(book)
    await db.commit()
    return f"Book with id {book_id} deleted successfully"