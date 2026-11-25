
animales = [
    ["Lobo ibérico", "Mamífero", 2500],
    ["Lince ibérico", "Mamífero", 1668],
    ["Quebrantahuesos", "Ave", 2000],
    ["Oso pardo", "Mamífero", 500]
]


def comprobar_estado(especie: str) -> str:
    """Comprueba el estado de conservación de una especie"""

    encontrada = False

    for animal in animales:

        if animal[0].lower() == especie.lower():

            encontrada = True
            ejemplares = animal[2]

            if ejemplares == 0:
                resultado = "Extinto"

            elif ejemplares <= 500:
                resultado = "En peligro crítico"

            elif ejemplares <= 2000:
                resultado = "En peligro"

            else:
                resultado = "Amenazado"

            return resultado

    if encontrada == False:
        raise ValueError("La especie no está en la lista")


print(comprobar_estado("Lobo ibérico"))
print(comprobar_estado("Oso pardo"))
print(comprobar_estado("Lince ibérico"))

