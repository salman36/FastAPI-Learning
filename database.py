from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Prefer PostgreSQL in real environment; fall back to SQLite for tests/local dev
POSTGRES_DSN = "postgresql://postgres:P%40ssword2026%21@localhost:5432/blogdb"

try:
	engine = create_engine(POSTGRES_DSN)
except Exception:
	# psycopg2 not available or cannot connect — use lightweight SQLite for tests
	SQLITE_DSN = "sqlite:///./test.db"
	engine = create_engine(SQLITE_DSN, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()