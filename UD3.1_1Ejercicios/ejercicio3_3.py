def cambiar_divisa(cantidad, divisa_origen, divisa_destino):
    
    divisa_origen = divisa_origen.lower()
    divisa_destino = divisa_destino.lower()

    if divisa_origen == divisa_destino:
        resultado = cantidad

    elif divisa_origen == "euro" and divisa_destino == "dolar":
        resultado = cantidad * 1.09

    elif divisa_origen == "euro" and divisa_destino == "yen":
        resultado = cantidad * 163.38

    elif divisa_origen == "dolar" and divisa_destino == "euro":
        resultado = cantidad * 0.92

    elif divisa_origen == "dolar" and divisa_destino == "yen":
        resultado = cantidad * 149.67

    elif divisa_origen == "yen" and divisa_destino == "euro":
        resultado = cantidad * 0.0061

    elif divisa_origen == "yen" and divisa_destino == "dolar":
        resultado = cantidad * 0.0067

    else:
        return "Divisa no válida"

    return round(resultado, 3)


# Ejemplo de uso
print(cambiar_divisa(10, "euro", "dolar"))