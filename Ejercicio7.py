lista = []
nuevaTarea = {"Tarea":"Tarea 1" , "Descripcion": "Descripción de la tarea 1",
           "Fecha limite": "2024-06-30", "Prioridad": "Baja"}
print("Lista de tareas:")

for n in range(2):
    Tarea = input("Ingrese el nombre de la tarea: ")
    Descripcion = input("Ingrese la descripción de la tarea: ") 
    Fecha_limite = input("Ingrese la fecha límite de la tarea (YYYY-MM-DD): ")
    Prioridad = input("Ingrese la prioridad de la tarea (Baja, Media, Alta): ")

    nuevaTarea["Tarea"] = Tarea
    nuevaTarea["Descripcion"] = Descripcion
    nuevaTarea["Fecha limite"] = Fecha_limite
    nuevaTarea["Prioridad"] = Prioridad
    lista.append(nuevaTarea.copy())

print("\nTareas actualizadas:")
for tarea in lista:
    print(f"Tarea: {tarea['Tarea']}, Descripción: {tarea['Descripcion']}, Fecha límite: {tarea['Fecha limite']}, Prioridad: {tarea['Prioridad']}")