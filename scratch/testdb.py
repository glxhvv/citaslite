import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, create_engine

from app.models import Service


engine = create_engine("sqlite:///citas.db")

with Session(engine) as session:
    servicio_ok = Service(name="corte de cabello", duration_min=30)
    session.add(servicio_ok)
    session.commit()
    session.refresh(servicio_ok)
    print(
        f"Guardado con exito: ID:{servicio_ok.id}, "
        f"Nombre={servicio_ok.name}"
    )

    try:
        servicio_malo = Service(name="Servicio no valido", duration_min=5)
        session.add(servicio_malo)
        session.commit()
    except ValidationError as e:
        print("PRUEBA VALIDACION!")
        print(e)
    except IntegrityError as e:
        session.rollback()
        print("PRUEBA INTEGRIDAD!")
        print(e.orig)