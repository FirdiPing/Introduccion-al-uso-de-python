# Actividad 2.2, pasar a funciones estrictas los ejercicios 1-3 y el 9 de la 2.1
# Vamos a definir los tipos de entreda  los de salida
# En caso del de los primeros, devolvemos true o false


def calcular_factorial(n):
    if n == 0:
        return 1
    else:
        return n * calcular_factorial(n-1)

num1 = int(input("Introduce un numero: "))

result = calcular_factorial(num1)
print("El resultado es ", result)