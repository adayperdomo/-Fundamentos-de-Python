# Calculador Geométrica. Usar funciones para calcular Área triángulo, rectángulo y círculo. Además del volumen de un prisma y una esfera. El programa principal debe tener un menú para elegir que cálculo.

import math

def area_triangulo():
    base = int(input("Introduzca la base: "))
    altura = int(input("Introduzca la altura: "))
    area = (base*altura)/2
    print("El área del triángulo es: ", area)

def area_rectangulo():
    base = int(input("Introduzca la base: "))
    altura = int(input("Introduzca la altura: "))
    area = (base*altura)
    print("El área del rectángulo es: ", area)

def area_circulo():
    radio = int(input("Introduzca el radio: "))
    area = (math.pi*(radio*radio))
    print("El área del circulo es: ", area)

def volumen_prisma():
    largo = int(input("Introduzca el largo: "))
    ancho = int(input("Introduzca el ancho: "))
    altura = int(input("Introduzca la altura: "))
    volumen = (largo*ancho*altura)
    print("El volumen del prisma es: ", volumen)

def volumen_esfera():
    radio = int(input("Introduzca el radio: "))
    volumen = ((4/3)*math.pi*(radio*radio*radio))
    print("El volumen de la esfera es: ", volumen)

x = 0

while x == 0:
    print("Bienvenido a la calculadora geométrica seleccione una opción: \n 1) Calcular Área triángulo \n 2) Calcular Área rectángulo \n 3) Calcular Área Círculo \n 4) Calcular volumen de un prisma \n 5) Calcular volumen de una esfera \n 6) Salir")

    opc = int(input("Seleccione una opción: "))
    
    if opc == 6:
        break
    elif opc == 1:
        area_triangulo()
    elif opc == 2:
        area_rectangulo()
    elif opc == 3:
        area_circulo()
    elif opc == 4:
        volumen_prisma()
    elif opc == 5:
        area_circulo()
    else:
        print("Opción incorrecta")
