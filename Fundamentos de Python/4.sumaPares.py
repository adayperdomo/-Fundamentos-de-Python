# 4º Programa que sume los n primeros números pares.

print("Suma los n primeros números pares") # Salida por pantalla

num2 = int(input("Introduce otro número: ")) # Se crea la variable "num2" con un input

par = 0 # Se crea la variable "par" con el valor de 0
contador = 0 # Se crea la variable "contador" con el valor de 0

for i in range (num2): # Bucle para recorrer la variable "num2"
    if i % 2 == 0: # Condición para selecionar solo números pares
        par += i # Se suma a la variable "par"
        contador += 1 # Se le suma uno a la varible

print(par) # Salida por pantalla de la variable "par"
print("Numeros pares sumados: ", contador) # Salida por pantalla de la variable "contador"