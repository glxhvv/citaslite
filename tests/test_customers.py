from fastapi.testclient import TestClient
from app.models import Customer
from sqlmodel import Session
import pytest


#tests forr customer creation
@pytest.mark.parametrize("name, phone, expected_status", [
        ("Jesus Arredondo", "6866706767", 201),
        ("John Doe", "555123457", 422),
        ("", "6866706767", 422),  # Invalid name
        ("Jane Smith", "abc1234567", 422),  # Invalid phone
    ])
def test_customer(client: TestClient, name: str, phone: str, expected_status: int):
    response = client.post(
        "/customers", json={"name": name, "phone": phone})
    data = response.json()

    assert response.status_code == expected_status
    if expected_status == 201:
        assert data["name"] == name
        assert data["phone"] == phone
        assert data["id"] is not None

def test_customer_phone_letters(client: TestClient):
    response = client.post(
        "/customers", json={"name": "Jesus Arredondo", "phone":"6866700abc"})
    assert response.status_code == 422

def test_customer_name_one_character(client: TestClient):
    response = client.post(
        "/customers",
        json={"name": "J", "phone": "6866706767"},
    )
    assert response.status_code == 422

def test_customer_name_eighty_one_characters(client: TestClient):
    response = client.post(
        "/customers",
        json={"name": "J" * 81, "phone": "6866706767"},
    )
    assert response.status_code == 422

def test_customer_consent_reminders(session: Session, client: TestClient):
    response = client.post(
        "/customers",
        json={
            "name": "Jesus Arredondo",
            "phone": "6866706767",
            "consent_reminders": 1,
            "consent_at": "2026-12-23T22:00:00",
        },
    )
    data = response.json()
    customer_in_db = session.get(Customer, data["id"])

    assert response.status_code == 201
    assert customer_in_db is not None
    assert customer_in_db.consent_reminders == 0
    assert customer_in_db.consent_at is None

#test for customer raadingg
def test_read_customer(session: Session, client: TestClient):
    customer1 = Customer(name="Jesus Arredondo", phone="6866706767")
    session.add(customer1)
    session.commit()

    response = client.get(f"/customers/{customer1.id}")
    data = response.json()

    assert response.status_code == 200
    assert data["name"] == customer1.name
    assert data["phone"] == customer1.phone
    assert data["id"] == customer1.id
#test for customer update
def test_update_customer(session: Session, client: TestClient):
    customer1 = Customer(name="Jesus Arredondo", phone="6866706767")
    session.add(customer1)
    session.commit()

    response = client.put(f"/customers/{customer1.id}", json={"name": "Jesus Arredondo Jr.", "phone":"6866706768"})
    data = response.json()

    assert response.status_code == 200
    assert data["name"] == "Jesus Arredondo Jr."
    assert data["phone"] == "6866706768"
    assert data["id"] == customer1.id

def test_update_customer_preserves_consent(session: Session, client: TestClient):
    customer1 = Customer(
        name="Jesus Arredondo",
        phone="6866706767",
        consent_reminders=1,
        consent_at="2026-12-23T22:00:00",
    )
    session.add(customer1)
    session.commit()
    customer_id = customer1.id

    response = client.put(
        f"/customers/{customer_id}",
        json={"name": "Jesus Arredondo Jr.", "phone": "6866706768"},
    )
    customer_in_db = session.get(Customer, customer_id)

    assert response.status_code == 200
    assert customer_in_db is not None
    assert customer_in_db.consent_reminders == 1
    assert customer_in_db.consent_at == "2026-12-23T22:00:00"

def test_read_customer_not_found(client: TestClient):
    response = client.get("/customers/999")
    assert response.status_code == 404

def test_update_customer_not_found(client: TestClient):
    response = client.put(
        "/customers/999",
        json={"name": "Cliente inexistente", "phone": "6866706767"},
    )
    assert response.status_code == 404

def test_list_customers(session: Session, client: TestClient):
    customer1 = Customer(name="Jesus Arredondo", phone="6866706767")
    session.add(customer1)
    session.commit()

    response = client.get("/customers")
    data = response.json()

    assert response.status_code == 200
    assert any(customer["id"] == customer1.id for customer in data)
#test for customer deletion

def test_delete_customer(session: Session, client: TestClient):
    customer1 = Customer(name="Jesus Arredondo Jr", phone="6866706768")
    session.add(customer1)
    session.commit()

    first_response = client.delete(f"/customers/{customer1.id}")
    second_response = client.delete(f"/customers/{customer1.id}")
    customer_in_db = session.get(Customer, customer1.id)   

    assert first_response.status_code == 200
    assert second_response.status_code == 404
    assert customer_in_db is None