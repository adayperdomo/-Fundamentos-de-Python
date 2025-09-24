# 6º Programa que cuente la cantidad total de vocales, de "a", "e", "i", "o" y "u". De una cadena solicitada al usuario.

text = str(input("Introduce un texto: ")) # Se crea la variable "text" con un input
contador = 0 # Se crea la variable "contador" con el valor de 0
vocales = "aeiouAEIOU" # Se crea la variable "vocales" cone el valor de la vocales

for caracter in text: # Comprobamos cada caracter con la variable "text"
    if caracter in vocales: # Se comprueba que hay vocales en el texto
        contador += 1 # Se le suma al contador uno

print(contador) # Salida por pantalla de la variable contador
