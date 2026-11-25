# Actividad 2.2, pasar a funciones estrictas los ejercicios 1-3 y el 9 de la 2.1
# Vamos a definir los tipos de entreda  los de salida
# En caso del de los primeros, devolvemos true o false


def calcular_potencia(base, potencia):
    if base < 1 or potencia < 0:
        return "Error: datos incorrectos"
    else:
        return base ** potencia


base = int(input("Introduce la base: "))
potencia = int(input("Introduce la potencia: "))

result = calcular_potencia(base, potencia)
print("El resultado es ", result)