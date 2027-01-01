from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker 
from sqlalchemy.orm import base
from config import setting

Engine = create_engine(setting.database_url)
create_session = sessionmaker(autoflush=False,autocommit=False,bind=Engine)

def get_db():
    db = create_session()
    try:
        yield db

    except :
        db.close()


