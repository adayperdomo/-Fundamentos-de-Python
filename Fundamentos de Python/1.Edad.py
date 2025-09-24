# 1ºHacer un programa que tras la lectura por pantalla de la edad de una persona, determina si es o no mayor de edad
 
edad = int(input("Indique su edad: ")) # Se crea la variable "edad" con un input

if edad < 18: #Condición que si la variable es menor a 18
    print("No eres mayor de edad") #Salida por pantalla si se cumple la condición anterior
else: # # En el caso contrario
    print("Eres mayor edad") #Salida por pantalla 