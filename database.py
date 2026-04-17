

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cc0b8f33c9ec4e8e9385d7cd6532189c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzY0MzEyMzksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5YjhkLTg5MDEtN2YyYi05NjJjLTNiNWZjNjRlMTU1MiJdfSwicnciOnsibnMiOlsiMDE5ZDliOGQtODkwMS03ZjJiLTk2MmMtM2I1ZmM2NGUxNTUyIl19fSwicmlkIjoiODEwZjJiNGYtZDhlNi00ZTIzLWI2MjItNTllOWNlMmM2YjlmIn0.WNI6v1pU7Dc1sq8g1SQ1YnYstdayx857ULUh_-q-Gu5hRHPFHYxTwGh0dggQUDRSo5h2n6OVCjUiNQJCMh7ABg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

