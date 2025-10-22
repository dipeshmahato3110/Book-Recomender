from typing import List
from sqlalchemy.orm import Session
from . import crud, models
from sqlalchemy import func, text

def recommend_for_user(db: Session, user_id: int, limit: int = 10):
    # 1) top genres
    genre_counts = (
        db.query(models.BookGenre.genre_id, func.count().label('cnt'))
        .join(models.UserBook, models.BookGenre.book_id == models.UserBook.book_id)
        .filter(models.UserBook.user_id == user_id, models.UserBook.status == 'completed')
        .group_by(models.BookGenre.genre_id)
        .order_by(func.count().desc())
        .limit(3)
        .all()
    )
    top_genre_ids = [g.genre_id for g in genre_counts]

    # 2) candidates
    candidates = crud.get_popular_books_in_genres(db, top_genre_ids, limit=50)

    # 3) read books
    read_books = crud.get_user_read_books(db, user_id)
    read_book_ids = [rb.book_id for rb in read_books]

    if not read_book_ids:
        candidates = [b for b in candidates if b.id not in read_book_ids]
        return candidates[:limit]

    scores = {}
    for book in candidates:
        base = (book.avg_rating or 0) + (book.total_ratings or 0) * 0.01
        scores[book.id] = base

    # co-read boost
    for rb in read_book_ids:
        sql = text("""
            SELECT ub2.book_id AS book_id, COUNT(*) AS cnt
            FROM user_books ub1
            JOIN user_books ub2 ON ub1.user_id = ub2.user_id AND ub1.book_id <> ub2.book_id
            WHERE ub1.book_id = :rb AND ub1.status='completed' AND ub2.status='completed'
            GROUP BY ub2.book_id
        """)
        rows = db.execute(sql, {'rb': rb}).fetchall()
        for row in rows:
            bid = int(row['book_id']) if 'book_id' in row.keys() else int(row[0])
            cnt = int(row['cnt']) if 'cnt' in row.keys() else int(row[1])
            if bid in scores:
                scores[bid] += cnt * 0.5

    for bid in read_book_ids:
        scores.pop(bid, None)

    sorted_ids = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:limit]
    rec_books = []
    for book_id, _ in sorted_ids:
        b = db.get(models.Book, book_id)
        if b:
            rec_books.append(b)
    return rec_books
