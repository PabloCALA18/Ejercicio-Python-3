"""Definir función, parámetros, retorno,
capturar un valor o varios"""
numbers = []

def funcion(c, ns):
    for i in range(c):
        n = int(input(f"Ingrese el número {i + 1}: "))
        ns.append(n)
    print(f"Los números ingresados son: {ns}")
    return ns

cantidad = int(input("Ingrese la cantidad de números a ingresar: "))
funcion(cantidad, numbers)