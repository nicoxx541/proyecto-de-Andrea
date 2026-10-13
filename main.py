
from datetime import datetime
from memoria import (
    iniciar_memoria,
    agregar_tarea,
    obtener_tareas,
    completar_tarea,
    obtener_recordatorios_pendientes,
    marcar_avisada
)


def mostrar_tareas():
    tareas = obtener_tareas()

    if not tareas:
        print("\nANDREA: No tienes tareas pendientes.")
        return

    print("\nANDREA: Tus tareas pendientes:")

    for identificador, descripcion, fecha_hora in tareas:
        if fecha_hora:
            fecha = datetime.fromisoformat(fecha_hora)
            texto_fecha = fecha.strftime("%d/%m/%Y %H:%M")
        else:
            texto_fecha = "Sin fecha"

        print(f"{identificador}. {descripcion} - {texto_fecha}")


def revisar_recordatorios():
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M")

    recordatorios = obtener_recordatorios_pendientes(ahora)

    for identificador, descripcion, fecha_hora in recordatorios:
        print("\n" + "=" * 45)
        print("🔔 RECORDATORIO DE ANDREA")
        print(f"Tarea: {descripcion}")
        print(f"Programada para: {fecha_hora}")
        print("=" * 45)

        marcar_avisada(identificador)


def crear_tarea():
    descripcion = input(
        "\nANDREA: ¿Qué necesitas recordar? "
    ).strip()

    if not descripcion:
        print("ANDREA: La descripción no puede estar vacía.")
        return

    fecha_texto = input(
        "Fecha y hora (DD/MM/AAAA HH:MM), "
        "o Enter para dejarla sin fecha: "
    ).strip()

    fecha_hora = None

    if fecha_texto:
        try:
            fecha = datetime.strptime(
                fecha_texto, "%d/%m/%Y %H:%M"
            )
            fecha_hora = fecha.strftime("%Y-%m-%d %H:%M")
        except ValueError:
            print("ANDREA: Fecha incorrecta. No guardé la tarea.")
            return

    agregar_tarea(descripcion, fecha_hora)
    print("ANDREA: ¡Listo! Guardé tu tarea.")


def main():
    iniciar_memoria()

    print("\n💜 Hola, soy ANDREA.")
    print("Tu agenda inteligente está funcionando.")

    while True:
        revisar_recordatorios()

        print("\n¿Qué quieres hacer?")
        print("1. Agregar tarea con fecha y hora")
        print("2. Ver mis tareas")
        print("3. Completar una tarea")
        print("4. Revisar recordatorios")
        print("5. Salir")

        opcion = input("\nElige una opción: ").strip()

        if opcion == "1":
            crear_tarea()

        elif opcion == "2":
            mostrar_tareas()

        elif opcion == "3":
            mostrar_tareas()

            try:
                identificador = int(
                    input("Número de tarea completada: ")
                )

                if completar_tarea(identificador):
                    print("ANDREA: ¡Tarea completada!")
                else:
                    print("ANDREA: No encontré esa tarea.")

            except ValueError:
                print("ANDREA: Escribe un número válido.")

        elif opcion == "4":
            revisar_recordatorios()
            print("ANDREA: Revisión terminada.")

        elif opcion == "5":
            print("ANDREA: ¡Hasta pronto!")
            break

        else:
            print("ANDREA: No entendí esa opción.")


if __name__ == "__main__":
    main()
