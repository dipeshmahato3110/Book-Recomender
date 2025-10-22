import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()
DB_URL = os.getenv('DATABASE_URL', 'mysql+mysqlconnector://root:root@db:3306/bookrec')

engine = create_engine(DB_URL, echo=False, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def wait_for_db(max_retries: int = 20, wait_seconds: int = 1):
    attempts = 0
    while attempts < max_retries:
        try:
            with engine.connect() as conn:
                return True
        except Exception:
            attempts += 1
            time.sleep(wait_seconds)
    return False
