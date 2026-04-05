from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# ✅ SQLite URL
DATABASE_URL = "sqlite:///./test.db"

# ✅ Engine (yahi pe tumhara code aayega)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# ✅ Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ✅ Base
Base = declarative_base()