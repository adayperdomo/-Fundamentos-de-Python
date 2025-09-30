# 9º Programa que detecte si una cadena es palíndromo o no.
palabra = input("Ingresa una palabra: ") # Pide al usuario que escriba una palabra y guarda la cadena resultante en la variable `palabra`.

palindromo = True # Inicializa la variable booleana `palindromo` en True.

longitud = 0 # Inicializa el contador `longitud` en 0. Se usará para contar cuántos caracteres tiene `palabra`.

for _ in palabra: # Recorre cada carácter en `palabra`. La variable `_` indica que no se usa el carácter en el bucle.
    longitud += 1 # Por cada iteración incrementa `longitud` en 1, de forma que al terminar `longitud` contiene el tamaño de la cadena.

for i in range(longitud // 2): # Recorre los índices desde 0 hasta la mitad entera de la palabra (no hace falta comprobar más).
    if palabra[i] != palabra[longitud - 1 - i]: # Compara el carácter en la posición `i` con el carácter en la posición opuesta:
        palindromo = False # Si los caracteres no coinciden, la palabra no es un palíndromo: se marca `palindromo = False`.
        break # Sale del bucle

if palindromo: # Si después de todas las comprobaciones `palindromo` sigue siendo True,
    print("La palabra", palabra, "es un palíndromo") # imprime que la palabra es un palíndromo.
   
else:
    print("La palabra", palabra, "no es un palíndromo")# Si `palindromo` es False, imprime que no lo es.
   