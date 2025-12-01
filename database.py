from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "your db Url"

engine = create_engine(db_url)
sessionLocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close() 