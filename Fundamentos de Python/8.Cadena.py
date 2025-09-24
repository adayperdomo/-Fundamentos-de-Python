# 8º Programa que al introducir un cadena y contar las veces que se repite una letra

cadena = str(input("Escribe una cadena: ")) # Se crea la variable con un string
let = str(input("Escribe una letra: ")) # Se crea la variable con un string

contador = 0 # Se crea la variable con valor 0

for char in cadena: # Recorre la cadena
    if char == let: # Si el caracter es igual a la letra
        contador += 1 # Se le suma uno al contador

print("La letra" , let, "aparece", contador, "veces") # Salida por pantalla 

