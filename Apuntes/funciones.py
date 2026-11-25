def sumatorio(numero: int) -> int:

    if numero < 0:
        raise ValueError("Número incorrecto")

    resultado = 0

    for i in range(numero + 1):
        resultado = resultado + i

    return resultado




def factorial(numero: int) -> int:

    if numero < 1:
        raise ValueError("Número incorrecto")

    resultado = 1

    for i in range(1, numero + 1):
        resultado = resultado * i

    return resultado




def aplicar_funcion(numero: int, funcion: str) -> int:

    funcion = funcion.lower()

    if funcion == "sumatorio":
        resultado = sumatorio(numero)

    elif funcion == "factorial":
        resultado = factorial(numero)

    else:
        raise ValueError("Función incorrecta")

    return resultado


animales = [
    ["Lobo ibérico", "Mamífero", 2500],
    ["Lince ibérico", "Mamífero", 1668],
    ["Quebrantahuesos", "Ave", 2000],
    ["Oso pardo", "Mamífero", 500]
]




def comprobar_estado(especie: str) -> str:

    for animal in animales:

        if animal[0].lower() == especie.lower():

            ejemplares = animal[2]

            if ejemplares == 0:
                return "Extinto"

            elif ejemplares <= 500:
                return "En peligro crítico"

            elif ejemplares <= 2000:
                return "En peligro"

            else:
                return "Amenazado"

    raise ValueError("Especie no encontrada")



def cambiar_divisa(cantidad: float,
                   divisa_inicial: str,
                   divisa_final: str) -> float:

    divisa_inicial = divisa_inicial.lower()
    divisa_final = divisa_final.lower()

    if cantidad < 0:
        raise ValueError("Cantidad incorrecta")

    if divisa_inicial not in ["euro", "dolar", "yen"]:
        raise ValueError("Divisa inicial incorrecta")

    if divisa_final not in ["euro", "dolar", "yen"]:
        raise ValueError("Divisa final incorrecta")

    resultado = cantidad

    if divisa_inicial == "euro":

        if divisa_final == "dolar":
            resultado = cantidad * 1.09

        elif divisa_final == "yen":
            resultado = cantidad * 163.38

    elif divisa_inicial == "dolar":

        if divisa_final == "euro":
            resultado = cantidad * 0.92

        elif divisa_final == "yen":
            resultado = cantidad * 149.67

    elif divisa_inicial == "yen":

        if divisa_final == "euro":
            resultado = cantidad * 0.0061

        elif divisa_final == "dolar":
            resultado = cantidad * 0.0067

    return round(resultado, 3) 