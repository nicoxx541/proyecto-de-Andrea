
import time
from datetime import datetime

from memoria import (
    iniciar_memoria,
    obtener_recordatorios_pendientes,
    marcar_avisada
)

from notificaciones import enviar_notificacion


def revisar():
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M")
    tareas = obtener_recordatorios_pendientes(ahora)

    for identificador, descripcion, fecha_hora in tareas:
        try:
            enviar_notificacion(
                "ANDREA 💜 - Recordatorio",
                descripcion
            )

            marcar_avisada(identificador)

            print(f"🔔 Recordatorio enviado: {descripcion}")

        except Exception as error:
            print(f"No pude enviar el aviso: {error}")


def main():
    iniciar_memoria()

    print("💜 ANDREA está vigilando tus recordatorios.")
    print("Puedes minimizar esta ventana.")
    print("Presiona Ctrl + C para detenerla.\n")

    try:
        while True:
            revisar()
            time.sleep(10)

    except KeyboardInterrupt:
        print("\nANDREA: Vigilancia detenida.")


if __name__ == "__main__":
    main()
