# 7º Programa que solicite una frase y que luego muestre un elemento concreto pedido al usuario.

fra = str(input("Escribe una frase: ")) # Se crea la variable fra con un string
num = int(input("Introduce un número: ")) # Se crea la vartiable con un input

if fra[num] == " ": # Si en la frase se elige un espacio 
    print("'Espacio'") # Salida por pantalla si se cumple la condición anterior
else: # En el caso contrario
    print(fra[num -1]) # Salida por pantalla de la posición menos uno
    
