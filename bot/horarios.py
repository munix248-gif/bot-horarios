"""Consultas a la base de datos de horarios (SQLite)."""
import sqlite3
from datetime import datetime
from pathlib import Path

RUTA_BD = Path(__file__).resolve().parent.parent / "data" / "horarios.db"
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def conectar(ruta=RUTA_BD):
    conexion = sqlite3.connect(ruta)
    conexion.row_factory = sqlite3.Row
    return conexion


def clases_del_dia(grupo, dia=None, conexion=None):
    """Devuelve las clases de un grupo (por ejemplo «ISC 7A») en un día de la semana."""
    dia = dia or DIAS[datetime.now().weekday()]
    conexion = conexion or conectar()
    return conexion.execute(
        """SELECT materia, salon, hora_inicio, hora_fin
           FROM clases WHERE UPPER(grupo) = UPPER(?) AND dia = ?
           ORDER BY hora_inicio""",
        (grupo.strip(), dia),
    ).fetchall()


def ocupacion_salon(salon, momento=None, conexion=None):
    """Indica qué clase hay en un salón en este momento y cuándo queda libre."""
    momento = momento or datetime.now()
    dia = DIAS[momento.weekday()]
    hora = momento.strftime("%H:%M")
    conexion = conexion or conectar()
    actual = conexion.execute(
        """SELECT materia, grupo, hora_fin FROM clases
           WHERE UPPER(salon) = UPPER(?) AND dia = ? AND hora_inicio <= ? AND hora_fin > ?""",
        (salon.strip(), dia, hora, hora),
    ).fetchone()
    return actual


def formatear_horario(grupo, clases, dia):
    if not clases:
        return f"No encontré clases de {grupo.upper()} el {dia}."
    lineas = [f"📅 {dia.capitalize()} · {grupo.upper()}"]
    for c in clases:
        lineas.append(f"{c['hora_inicio']}–{c['hora_fin']} · {c['materia']} · {c['salon']}")
    return "\n".join(lineas)
