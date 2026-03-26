#Contar palabras

palabras = ["manzana", "perro", "escuela", "montaña", "canción", "libro", "sol", "computadora"]
print(f"Cantidad de palabras en la lista: {len(palabras)}")

#Otra forma de contar palabras
acum = 0
for palabra in palabras:
    acum += 1   
print(f"Cantidad de palabras en la lista: {acum}")