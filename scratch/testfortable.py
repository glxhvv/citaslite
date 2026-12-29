from datetime import datetime, timezone

from sqlmodel import Field, SQLModel, Session, create_engine, select
from sqlmodel.pool import StaticPool


class TimestampRow(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
SQLModel.metadata.create_all(engine)

utc_value = datetime(2026, 12, 24, 16, 57, 37, tzinfo=timezone.utc)

with Session(engine) as session:
    session.add(TimestampRow(created_at=utc_value))
    session.commit()

with Session(engine) as session:
    row = session.exec(select(TimestampRow)).one()
    print(row.created_at.tzinfo)

