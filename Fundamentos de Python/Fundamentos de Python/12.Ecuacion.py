# Programa en Python una función que solucione una ecuación de segundo grado, muestre sus 2 soluciones o muestre que no tiene solución en los números reales

import math

a = float(input("Introduzca a: "))
b = float(input("Introduzca b: "))
c = float(input("Introduzca c: "))

discriminante = ((b*b) - 4 * a * c)

if discriminante < 0:
    print("No tiene solución en los números reales")
else:
    raiz = math.sqrt(discriminante)
    final1 = (-b + raiz)/(2*a)
    final2 = (-b - raiz)/(2*a)
    print("x1 = ", final1, "\n x2 = ", final2)
    