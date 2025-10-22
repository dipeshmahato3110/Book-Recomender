from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from .db import get_db, Base, engine, wait_for_db
from . import models, schemas, recommender
from sqlalchemy.orm import Session

app = FastAPI(title='BookRec API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if wait_for_db(max_retries=30, wait_seconds=1):
    Base.metadata.create_all(bind=engine)
else:
    print("Warning: DB not available at startup — tables may not be created yet.")

@app.get('/health')
def health():
    return {"status": "ok"}

@app.get('/recommendations/{user_id}', response_model=list[schemas.BookOut])
def get_recommendations(user_id: int, db: Session = Depends(get_db)):
    recs = recommender.recommend_for_user(db, user_id)
    return recs

@app.get('/books', response_model=list[schemas.BookOut])
def list_books(db: Session = Depends(get_db)):
    return db.query(models.Book).limit(100).all()
