from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.db import get_db
from app.db import crud
from app import schemas

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.get("/", response_model=list[schemas.BookOut])
def get_books(category_id: int | None = None,
              db: Session = Depends(get_db)):
    return crud.get_books(db, category_id)


@router.get("/{book_id}", response_model=schemas.BookOut)
def get_book(book_id: int,
             db: Session = Depends(get_db)):

    book = crud.get_book(db, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book


@router.post(
    "/",
    response_model=schemas.BookOut,
    status_code=status.HTTP_201_CREATED
)
def create_book(book: schemas.BookCreate,
                db: Session = Depends(get_db)):

    category = crud.get_category(db, book.category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return crud.create_book(
        db,
        title=book.title,
        description=book.description,
        price=book.price,
        url=book.url,
        category=category
    )


@router.put("/{book_id}", response_model=schemas.BookOut)
def update_book(book_id: int,
                data: schemas.BookUpdate,
                db: Session = Depends(get_db)):

    category = crud.get_category(db, data.category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    book = crud.update_book(
        db,
        book_id=book_id,
        title=data.title,
        description=data.description,
        price=data.price,
        url=data.url,
        category=category
    )

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book


@router.delete("/{book_id}")
def delete_book(book_id: int,
                db: Session = Depends(get_db)):

    deleted = crud.delete_book(db, book_id)

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return {"message": "Book deleted"}