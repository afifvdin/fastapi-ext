import os
from typing import Optional

from dotenv import load_dotenv
from sqlmodel import Field, Session, SQLModel, create_engine

load_dotenv()

engine = create_engine(
    os.getenv("DATABASE_URL"), connect_args={"check_same_thread": False}
)


def get_db_session():
    with Session(engine) as session:
        yield session


class Note(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    content: str = Field(index=True)
    image_url: Optional[str] = Field(default="")
