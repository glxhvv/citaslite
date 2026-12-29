import pytest

from app.models import Appointment, AppointmentStatus


def test_appointment_default_status():
    appointment = Appointment(
        customer_id=1,
        service_id=1,
        starts_at_utc=1_800_000_000,
        ends_at_utc=1_800_000_900,
    )

    assert appointment.status is AppointmentStatus.scheduled
    assert appointment.status.value == "scheduled"


@pytest.mark.parametrize(
    ("status", "expected_value", "expected_display"),
    [
        (AppointmentStatus.scheduled, "scheduled", "AppointmentStatus.scheduled"),
        (AppointmentStatus.completed, "completed", "AppointmentStatus.completed"),
        (AppointmentStatus.canceled, "canceled", "AppointmentStatus.canceled"),
    ],
)
def test_appointment_status_value_and_display(
    status: AppointmentStatus,
    expected_value: str,
    expected_display: str,
):
    assert status.value == expected_value
    assert str(status) == expected_display


@pytest.mark.parametrize(
    ("status", "expected_print"),
    [
        (AppointmentStatus.scheduled, "AppointmentStatus.scheduled\n"),
        (AppointmentStatus.completed, "AppointmentStatus.completed\n"),
        (AppointmentStatus.canceled, "AppointmentStatus.canceled\n"),
    ],
)
def test_appointment_status_print(
    capsys: pytest.CaptureFixture[str],
    status: AppointmentStatus,
    expected_print: str,
):
    print(status)

    captured = capsys.readouterr()
    assert captured.out == expected_print