from datetime import datetime, timezone as TZ, timedelta
from zoneinfo import ZoneInfo as ZI

tz = ZI("America/Tijuana")

hora_local = datetime(2027, 3, 14, 1, 30, tzinfo=tz)

suma_local = hora_local + timedelta(hours=1)

en_utc = hora_local.astimezone(TZ.utc)
suma_utc = en_utc + timedelta(hours=1)
suma_convertida = suma_utc.astimezone(tz)

print("Local original:", hora_local.isoformat())
print("Suma local:", suma_local.isoformat())
print("Suma UTC:", suma_utc.isoformat())
print("Suma UTC vuelta a local:", suma_convertida.isoformat())