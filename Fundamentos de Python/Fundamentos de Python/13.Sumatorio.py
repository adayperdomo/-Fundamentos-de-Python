# Calcular para cualquier n --> Σ

n = int(input("Introduzca un número: "))

factoN = 1
result = 0 

for i in range (1, n + 1):
    factoN *= i
    sumatorio = (i*(i - 1)) / factoN
    result += sumatorio

print(f"{result:.2f}")