tareas = []

def agregar_tarea():
    descripcion = input("Descripción de la tarea: ")
    fecha = input("Fecha límite (dd/mm/aaaa): ")
    prioridad = input("Prioridad (alta, media, baja): ")

    tarea = {
        "descripcion": descripcion,
        "fecha": fecha,
        "prioridad": prioridad
    }

    tareas.append(tarea)
    print("Tarea agregada correctamente\n")


def mostrar_tareas():
    if len(tareas) == 0:
        print("No hay tareas cargadas\n")
    else:
        print("\n📋 Lista de tareas:")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}. {tarea['descripcion']} | Fecha: {tarea['fecha']} | Prioridad: {tarea['prioridad']}")
        print()


def menu():
    while True:
        print("---- MENÚ ----")
        print("1. Agregar tarea")
        print("2. Mostrar tareas")
        print("3. Salir")

        opcion = input("Elegí una opción: ")

        if opcion == "1":
            agregar_tarea()
        elif opcion == "2":
            mostrar_tareas()
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida\n")


menu()