from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

from app.config import settings

# pre_ping: Neon drops idle connections when it goes to sleep.
engine = create_engine(
    settings.database_url, pool_pre_ping=True, connect_args={"connect_timeout": 10}
)


class Base(DeclarativeBase):
    pass


def get_db() -> Iterator[Session]:
    with Session(engine) as session:
        yield session
