# 4. Verificación de Palíndromos
import unicodedata 
palabra = input("Ingresa una palabra: ")
palabra = palabra.lower()
palabra = unicodedata.normalize('NFD', palabra)
palabra = ''.join(c for c in palabra if unicodedata.category(c) != 'Mn')

for i in range(len(palabra)):
   if palabra[i] != palabra[-(i+1)]:
        print(f"{palabra} no es un palíndromo.")
        break
else:
    print(f"{palabra} es un palíndromo.")