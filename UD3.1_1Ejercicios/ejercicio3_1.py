
def sumatorio(numero: int) -> int:
    """Suma todos los números desde 0 hasta el número indicado"""

    if numero < 0:
        raise ValueError("El número no puede ser negativo")

    resultado = 0

    for i in range(numero + 1):
        resultado = resultado + i

    return resultado


def factorial(numero: int) -> int:
    """Multiplica todos los números desde 1 hasta el número indicado"""

    if numero < 1:
        raise ValueError("El número debe ser igual o mayor que 1")

    resultado = 1

    for i in range(1, numero + 1):
        resultado = resultado * i

    return resultado


def aplicar_funcion(numero: int, funcion: str) -> int:
    """Ejecuta el sumatorio o factorial dependiendo de la función indicada"""

    funcion = funcion.lower()

    if funcion == "sumatorio":
        resultado = sumatorio(numero)

    elif funcion == "factorial":
        resultado = factorial(numero)

    else:
        raise ValueError("La función debe ser sumatorio o factorial")

    return resultado


print(aplicar_funcion(3, "factorial"))
print(aplicar_funcion(3, "sumatorio"))
