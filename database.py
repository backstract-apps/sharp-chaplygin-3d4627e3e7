

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5bdccb751f794231b16e0eb47ad688f4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU4MjA0MTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ3NzI1LTA3MDEtNzI5Ny1hNjRjLTUyMjQ0YzgxYjk3MiJdfSwicnciOnsibnMiOlsiMDE5ZDc3MjUtMDcwMS03Mjk3LWE2NGMtNTIyNDRjODFiOTcyIl19fSwicmlkIjoiYjIwYjhhZWEtNjg4OS00ZDM0LTg3Y2QtYTExZTc5MGFkZjE3In0.XUF5YgNVTyKtUX6PsNMiON5cmhJaXE9izeH4u8iZB1BPtveThpBX8a_9xI_RakHt8NlU_AXQ0EvgPZrIU5XeAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

