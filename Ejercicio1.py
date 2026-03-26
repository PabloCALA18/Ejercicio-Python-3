"""""1. Define una lista de diccionarios que 
represente información personal.
nombre,edad. Luego, accede a
elementos específicos de la lista, 
como el primer diccionario, el nombre 
de la primera persona y la edad de la 
segunda persona, para finalmente imprimir
los resultados en la consola.
"""
personas = [
    {"nombre": "Juan", "edad": 25},
    {"nombre": "Ana", "edad": 30},
    {"nombre": "Carlos", "edad": 22}
]

for persona in personas:
    print(f"Nombre: {persona['nombre']}, Edad: {persona['edad']}")