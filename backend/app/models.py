from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, Date
from .db import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True)
    email = Column(String(255))

class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    author = Column(String(255))
    avg_rating = Column(Float, default=0)
    total_ratings = Column(Integer, default=0)
    publish_year = Column(Integer)
    description = Column(Text)

class Genre(Base):
    __tablename__ = 'genres'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True)

class BookGenre(Base):
    __tablename__ = 'book_genres'
    book_id = Column(Integer, ForeignKey('books.id'), primary_key=True)
    genre_id = Column(Integer, ForeignKey('genres.id'), primary_key=True)

class UserBook(Base):
    __tablename__ = 'user_books'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    book_id = Column(Integer, ForeignKey('books.id'))
    status = Column(String(30))
    started_at = Column(Date)
    finished_at = Column(Date)
    rating = Column(Integer)
