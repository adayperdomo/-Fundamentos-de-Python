# Hacer una calculadora, cuyas operaciones sean funciones

num = []

while True:
    intro = input("Introduce un número escribe '!' para terminar: ").strip()
    if intro == "!":
        break
    try:
        n = float(intro)
        num.append(n)
    except ValueError:
        print("Opción no valida")

def suma():
    total = 0
    for i in num:
        total += i
    print("Suma: ", total)

def resta():
    total = 0
    for i in num:
        total -= i
    print("Resta: ", total)

def multiplicacion():
    total = 0
    for i in num:
        total *= i
    print("Multiplicación: ", total)

def division():
    total = 0

    if len(num) != 2:
        print("No se puede dividir con más de dos númreros")
    try:
        total = num[0] / num[1]
        print("División:", total)

    except ZeroDivisionError:
        print("No se puede dividir entre cero")

x = 0

while x == 0:
    print("Bienvenido a la calculadora seleccione una opción: \n 1) Suma \n 2) Resta \n 3) Multiplicación \n 4) División \n 5) Salir")

    opc = int(input("Seleccione una opción: "))
    
    if opc == 5:
        break
    elif opc == 1:
        suma()
    elif opc == 2:
        resta()
    elif opc == 3:
        multiplicacion()
    elif opc == 4:
        division()
    else:
        print("Opción incorrecta")
    