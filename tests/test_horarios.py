import sqlite3
from datetime import datetime
from pathlib import Path

from bot import horarios

ESQUEMA = (Path(__file__).resolve().parent.parent / "data" / "esquema.sql").read_text(encoding="utf-8")


def bd():
    conexion = sqlite3.connect(":memory:")
    conexion.row_factory = sqlite3.Row
    conexion.executescript(ESQUEMA)
    return conexion


def test_clases_del_dia_ordenadas_y_sin_importar_mayusculas():
    clases = horarios.clases_del_dia("isc 7a", "martes", conexion=bd())
    assert [c["hora_inicio"] for c in clases] == ["07:00", "08:40", "11:00", "12:40"]


def test_ocupacion_de_salon():
    martes_9am = datetime(2026, 12, 1, 9, 0)  # 1 de diciembre de 2026 es martes
    actual = horarios.ocupacion_salon("b12", martes_9am, conexion=bd())
    assert actual["materia"] == "Sistemas Operativos"
    assert actual["hora_fin"] == "10:20"


def test_mensaje_sin_clases():
    assert "No encontré" in horarios.formatear_horario("ISC 1Z", [], "lunes")
