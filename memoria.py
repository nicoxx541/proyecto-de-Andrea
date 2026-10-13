
import sqlite3
from pathlib import Path

BASE_DATOS = Path(__file__).with_name("andrea.db")


def conectar():
    return sqlite3.connect(BASE_DATOS)


def iniciar_memoria():
    with conectar() as conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS tareas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descripcion TEXT NOT NULL,
                completada INTEGER DEFAULT 0
            )
        """)

        columnas = {
            fila[1]
            for fila in conexion.execute("PRAGMA table_info(tareas)")
        }

        if "fecha_hora" not in columnas:
            conexion.execute(
                "ALTER TABLE tareas ADD COLUMN fecha_hora TEXT"
            )

        if "avisada" not in columnas:
            conexion.execute(
                "ALTER TABLE tareas ADD COLUMN avisada INTEGER DEFAULT 0"
            )


def agregar_tarea(descripcion, fecha_hora=None):
    with conectar() as conexion:
        conexion.execute(
            """
            INSERT INTO tareas (descripcion, fecha_hora)
            VALUES (?, ?)
            """,
            (descripcion, fecha_hora)
        )


def obtener_tareas():
    with conectar() as conexion:
        return conexion.execute("""
            SELECT id, descripcion, fecha_hora
            FROM tareas
            WHERE completada = 0
            ORDER BY
                CASE WHEN fecha_hora IS NULL THEN 1 ELSE 0 END,
                fecha_hora,
                id
        """).fetchall()


def completar_tarea(id_tarea):
    with conectar() as conexion:
        cursor = conexion.execute(
            """
            UPDATE tareas
            SET completada = 1
            WHERE id = ? AND completada = 0
            """,
            (id_tarea,)
        )
        return cursor.rowcount > 0


def obtener_recordatorios_pendientes(ahora):
    with conectar() as conexion:
        return conexion.execute(
            """
            SELECT id, descripcion, fecha_hora
            FROM tareas
            WHERE completada = 0
              AND avisada = 0
              AND fecha_hora IS NOT NULL
              AND fecha_hora <= ?
            ORDER BY fecha_hora
            """,
            (ahora,)
        ).fetchall()


def marcar_avisada(id_tarea):
    with conectar() as conexion:
        conexion.execute(
            "UPDATE tareas SET avisada = 1 WHERE id = ?",
            (id_tarea,)
        )
