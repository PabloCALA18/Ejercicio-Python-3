a = int(input("Ingrese un número: "))
b = int(input("Ingrese otro número: "))    

suma = lambda a, b: a + b
multiplicacion = lambda a, b: a * b

print(f"La suma de {a} y {b} es: {suma(a, b)}")
print(f"La multiplicación de {a} y {b} es: {multiplicacion(a, b)}")