from sqlalchemy.orm import Session
from . import models
from typing import List

def get_user_read_books(db: Session, user_id: int):
    return db.query(models.UserBook).filter(models.UserBook.user_id == user_id, models.UserBook.status == 'completed').all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def get_books_not_read_by_user(db: Session, user_id: int):
    sub = db.query(models.UserBook.book_id).filter(models.UserBook.user_id == user_id)
    return db.query(models.Book).filter(~models.Book.id.in_(sub)).all()

def get_popular_books_in_genres(db: Session, genre_ids: List[int], limit: int = 20):
    from sqlalchemy import desc
    if not genre_ids:
        return db.query(models.Book).order_by(desc(models.Book.avg_rating), desc(models.Book.total_ratings)).limit(limit).all()
    q = db.query(models.Book).join(models.BookGenre, models.Book.id == models.BookGenre.book_id)
    q = q.filter(models.BookGenre.genre_id.in_(genre_ids)).order_by(desc(models.Book.avg_rating), desc(models.Book.total_ratings)).limit(limit)
    return q.all()
