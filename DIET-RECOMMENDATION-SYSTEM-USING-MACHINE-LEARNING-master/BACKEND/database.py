from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

URL_DATABASE = 'mysql+pymysql://root:Ranshul%40123@127.0.0.1:3306/food'

engine = create_engine(URL_DATABASE)

SessionLocal=sessionmaker(autoflush=False,bind=engine)


Base=declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

