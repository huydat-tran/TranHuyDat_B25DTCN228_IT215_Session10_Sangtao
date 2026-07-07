from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DB_URL = "mysql+pymysql://root:loki1321@localhost:3306/shipment_db"

engine = create_engine(DB_URL)

LocalSession = sessionmaker(autoflush=False, bind=engine, expire_on_commit=False)

Base = declarative_base()


def get_db():
    db = LocalSession()

    try:
        yield db
    finally:
        db.close()
