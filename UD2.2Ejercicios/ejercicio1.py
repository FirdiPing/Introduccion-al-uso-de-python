# Actividad 2.2, pasar a funciones estrictas los ejercicios 1-3 y el 9 de la 2.1
# Vamos a definir los tipos de entreda  los de salida
# En caso del de los primeros, devolvemos true o false


def calcular_suma_hasta_n(n):
    if n < 0:
        return "Error: el número no puede ser menor que 0"
    else:
        return sum(range(1, n + 1))

num1 = int(input("Introduce un numero: "))

result = calcular_suma_hasta_n(num1)
print("El resultado es ", result)