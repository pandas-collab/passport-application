from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.core.config import config

engine = create_engine(config.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
