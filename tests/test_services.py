from fastapi.testclient import TestClient
from app.models import Service
from sqlmodel import Session

#tests for service creation owo
def test_create_service(client: TestClient):
    response = client.post(
        "/services", json={"name": "Limpieza", "duration_min": 90}
    )
    data = response.json()

    assert response.status_code == 201
    assert data["name"] == "Limpieza"
    assert data["duration_min"] == 90
    assert data["id"] is not None
    assert data["active"] == 1

def test_five_minute_service(client: TestClient):
    response = client.post(
        "/services", json={"name": "Perinatal", "duration_min": 5}
    )
    assert response.status_code == 422

def test_nameless_service(client: TestClient):
    response = client.post(
        "/services", json={"name": "", "duration_min" :60}
    )          
    assert response.status_code == 422

#tests for service reading
def test_read_service(session: Session, client: TestClient):
    service1 = Service(name="Limpieza", duration_min=90)
    session.add(service1)
    session.commit()

    response = client.get(f"/services/{service1.id}")
    data = response.json()

    assert response.status_code == 200
    assert data["name"] == service1.name
    assert data["duration_min"] == service1.duration_min
    assert data["active"] == 1
    assert data["id"] == service1.id


#tests for updating service data!!!!!!!!!!!1
def test_update_service(session: Session, client: TestClient):
    service1 = Service(name="Ortodoncia", duration_min=40)
    session.add(service1)
    session.commit()

    response = client.put(f"/services/{service1.id}", json={"name": "lavado dental!", "duration_min": 80})
    data = response.json()

    assert response.status_code == 200
    assert data["name"] == "lavado dental!"
    assert data["duration_min"] == 80
    assert data["active"] == 1
    assert data["id"] == service1.id

def test_no_existing_id_update_attempt(session : Session, client: TestClient):
    service1 = Service(name="ISMFOF", duration_min=40)
    session.add(service1)
    session.commit()
    ID = 90
    response = client.put(f"/services/{ID}", json={"name": "NOVEMBER", "duration_min": 80})

    assert response.status_code == 404

#tests for deleting services!!!!!!!!!!!!!
def test_delete_service(session: Session, client: TestClient):
    service1 = Service(name="Ortodoncia", duration_min=40)
    session.add(service1)
    session.commit()

    response = client.delete(f"/services/{service1.id}")

    service_in_db = session.get(Service, service1.id)

    assert response.status_code == 200
    assert service_in_db is None

def test_delete_service_twice(session: Session, client: TestClient):
    service1 = Service(name="Ortodoncia", duration_min=40)
    session.add(service1)
    session.commit()

    client.delete(f"/services/{service1.id}")
    response = client.delete(f"/services/{service1.id}")
    service_in_db = session.get(Service, service1.id)

    assert response.status_code == 404
    assert service_in_db is None