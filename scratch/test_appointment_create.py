from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

import pytest
from pydantic import ValidationError

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.models import AppointmentCreate


def create_appointment(starts_at_utc: int) -> AppointmentCreate:
    return AppointmentCreate(
        customer_id=1,
        service_id=1,
        starts_at_utc=starts_at_utc,
    )


def test_appointment_create_accepts_valid_seconds():
    now = datetime.now(timezone.utc)
    two_years_from_now = now + timedelta(days=365 * 2)

    assert create_appointment(int(now.timestamp())).starts_at_utc == int(
        now.timestamp()
    )
    assert create_appointment(
        int(two_years_from_now.timestamp())
    ).starts_at_utc == int(two_years_from_now.timestamp())


@pytest.mark.parametrize(
    "starts_at_utc",
    [
        0,
        5,
        int(datetime.now(timezone.utc).timestamp() * 1000),
        int(datetime(2200, 1, 1, tzinfo=timezone.utc).timestamp()),
    ],
)
def test_appointment_create_rejects_invalid_seconds(starts_at_utc: int):
    with pytest.raises(ValidationError):
        create_appointment(starts_at_utc)
