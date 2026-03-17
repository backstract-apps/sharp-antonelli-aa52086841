

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-49790af5763b43ee83838cab1bb5ee10-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMzODY2ODIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNlNjE1LTMzMDEtNzBiOC1hN2QzLTU4YTYzOTliZTNmOSJdfSwicnciOnsibnMiOlsiMDE5Y2U2MTUtMzMwMS03MGI4LWE3ZDMtNThhNjM5OWJlM2Y5Il19fSwicmlkIjoiMzFmNzRhOWMtN2JhNS00NjRkLWI1NTgtYzE2YTJiZjJkNmE2In0.xBMkRvFKiBXuNnGYWocqVWEl0heUxhm3zmVRsD2ATRbJ7X9fWw3GH9OxthAjiMn0KCKiK6GmTqGB840nkKOzBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

