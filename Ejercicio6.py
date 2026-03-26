map = lambda x: x*2
numbers = [1, 2, 3, 4, 5]   
duplicados_numbers = list(map(map, numbers))

print(f"Números originales: {numbers}")
print(f"Números duplicados: {duplicados_numbers}")