# 3º Programa que sume los n primeros números

print("Suma los n primeros números") # Salida por pantalla

num = int(input("Introduce un número: ")) # Creamos la variable "num" con un input

suma = 0 # Se asigna un valor a la variable

for i in range (num): # Bucle para recorrer la variable "num"
    suma += i + 1 # Suma los números anteriores de la variable "suma"

print(suma) # Salida por pantalla de la variable "suma"
