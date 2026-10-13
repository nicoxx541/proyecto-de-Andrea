
from datetime import datetime
from memoria import iniciar_memoria, obtener_tareas
from notificaciones import enviar_notificacion


def crear_resumen():
    ahora = datetime.now()
    hoy = ahora.date()

    dias = [
        "lunes", "martes", "miércoles",
        "jueves", "viernes", "sábado", "domingo"
    ]

    nombre_dia = dias[ahora.weekday()]
    tareas = obtener_tareas()

    tareas_hoy = []
    atrasadas = []

    for identificador, descripcion, fecha_hora in tareas:
        if not fecha_hora:
            continue

        fecha = datetime.fromisoformat(fecha_hora)

        if fecha.date() == hoy:
            tareas_hoy.append(
                f"{fecha.strftime('%H:%M')} - {descripcion}"
            )
        elif fecha.date() < hoy:
            atrasadas.append(descripcion)

    mensaje = (
        f"¡Muy buenos días! Hoy es {nombre_dia} "
        f"{ahora.strftime('%d/%m/%Y')}.\n"
    )

    if tareas_hoy:
        mensaje += (
            f"\nTienes {len(tareas_hoy)} "
            "tarea(s) programada(s) para hoy:\n"
        )
        mensaje += "\n".join(tareas_hoy)
    else:
        mensaje += "\nNo tienes tareas programadas para hoy."

    if atrasadas:
        mensaje += (
            f"\n\nAdemás, tienes {len(atrasadas)} "
            "tarea(s) atrasada(s)."
        )

    return mensaje


def main():
    iniciar_memoria()

    mensaje = crear_resumen()

    print("\n💜 RESUMEN MATUTINO DE ANDREA")
    print(mensaje)

    enviar_notificacion(
        "ANDREA 💜 - Buenos días",
        mensaje
    )


if __name__ == "__main__":
    main()
