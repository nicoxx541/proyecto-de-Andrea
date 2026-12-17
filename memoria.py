"""Memoria compatible con la estructura original de ANDREA."""
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from configuracion import PRIVADO

BASE_DATOS = PRIVADO / "andrea.db"

@contextmanager
def conectar():
    conexion = sqlite3.connect(BASE_DATOS, timeout=15)
    try:
        with conexion:
            yield conexion
    finally:
        conexion.close()

def iniciar_memoria():
    with conectar() as c:
        c.execute("CREATE TABLE IF NOT EXISTS tareas (id INTEGER PRIMARY KEY AUTOINCREMENT, descripcion TEXT NOT NULL, completada INTEGER DEFAULT 0)")
        columnas = {r[1] for r in c.execute("PRAGMA table_info(tareas)")}
        if "fecha_hora" not in columnas:
            c.execute("ALTER TABLE tareas ADD COLUMN fecha_hora TEXT")
        if "avisada" not in columnas:
            c.execute("ALTER TABLE tareas ADD COLUMN avisada INTEGER DEFAULT 0")
        c.execute("CREATE TABLE IF NOT EXISTS notas (id INTEGER PRIMARY KEY, contenido TEXT NOT NULL)")
        c.execute("CREATE TABLE IF NOT EXISTS agenda (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, inicio TEXT NOT NULL)")
        c.execute("CREATE TABLE IF NOT EXISTS ajustes (clave TEXT PRIMARY KEY, valor TEXT NOT NULL)")

def agregar_tarea(descripcion, fecha_hora=None):
    descripcion = descripcion.strip()
    if not descripcion or len(descripcion) > 500:
        raise ValueError("Descripción inválida (1 a 500 caracteres).")
    if fecha_hora:
        fecha_hora = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M").strftime("%Y-%m-%d %H:%M")
    with conectar() as c:
        return c.execute("INSERT INTO tareas (descripcion, fecha_hora) VALUES (?, ?)", (descripcion, fecha_hora)).lastrowid

def obtener_tareas():
    with conectar() as c:
        return c.execute("SELECT id, descripcion, fecha_hora FROM tareas WHERE completada=0 ORDER BY fecha_hora IS NULL, fecha_hora, id").fetchall()

def completar_tarea(id_tarea):
    with conectar() as c:
        return c.execute("UPDATE tareas SET completada=1 WHERE id=? AND completada=0", (id_tarea,)).rowcount > 0

def obtener_recordatorios_pendientes(ahora):
    with conectar() as c:
        return c.execute("SELECT id, descripcion, fecha_hora FROM tareas WHERE completada=0 AND avisada=0 AND fecha_hora IS NOT NULL AND fecha_hora<=? ORDER BY fecha_hora", (ahora,)).fetchall()

def marcar_avisada(id_tarea):
    with conectar() as c:
        c.execute("UPDATE tareas SET avisada=1 WHERE id=?", (id_tarea,))

def guardar_nota(contenido):
    contenido = contenido.strip()
    if not contenido or len(contenido)>2000:
        raise ValueError("Nota inválida.")
    with conectar() as c:
        return c.execute("INSERT INTO notas(contenido) VALUES(?)", (contenido,)).lastrowid

def notas():
    with conectar() as c:
        return c.execute("SELECT id, contenido FROM notas ORDER BY id DESC LIMIT 100").fetchall()

def guardar_agenda(eventos, sincronizado):
    with conectar() as c:
        c.execute("DELETE FROM agenda")
        c.executemany("INSERT INTO agenda(titulo,inicio) VALUES(?,?)", eventos)
        c.execute("INSERT OR REPLACE INTO ajustes VALUES('agenda_sync',?)",(sincronizado,))

def agenda():
    with conectar() as c:
        eventos = c.execute("SELECT titulo,inicio FROM agenda ORDER BY inicio LIMIT 200").fetchall()
        fecha = c.execute("SELECT valor FROM ajustes WHERE clave='agenda_sync'").fetchone()
    return {"eventos":eventos,"sincronizado":fecha[0] if fecha else None}
