# 2.Hacer un programa que al introducir una calificación, se muestre por pantalla si esta es INSUFICIENTE, SUFICIENTE, BIEN, NOTABLE O SOBRESALIENTE

print("Nota de examen: ") # Salida por pantalla 

nota = int(input("Introduce tu nota:")) # Creamos la nota con un input


if nota < 5: # Condición que si la variable es menor a 5
    print("Insuficiente") # Salida por pantalla

elif nota == 5 or nota == 6: # Condición que si la variable es igual 5 o igual a 6
    print("Bien") # Salida por pantalla

elif nota == 7 or nota == 8: # Condición que si la variable es igual 7 o igual a 8
    print("Notable") # Salida por pantalla

elif nota == 9 or nota == 10: # Condición que si la variable es igual 9 o igual a 10
    print("Sobresaliente") # Salida por pantalla

else: # En el caso contrario
    print("Introduce un valor válido") # Salida por pantalla