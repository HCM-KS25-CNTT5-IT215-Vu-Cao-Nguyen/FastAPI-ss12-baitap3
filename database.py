from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import create_engine

DATABASE_URL = "mysql+pymysql://root:karsir%4007@localhost:3306/fastapi_db"

engine = create_engine(DATABASE_URL, echo = True)

SessionLocal = sessionmaker(
    autoflush = False,
    autocommit = False,
    bind = engine
)

class Base(DeclarativeBase):
    pass

