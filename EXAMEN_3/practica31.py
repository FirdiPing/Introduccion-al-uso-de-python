def convertir_acciones(compañia : str, n_acciones : int, moneda : str) -> float:
    compañia = compañia.upper()
    moneda = moneda.lower()

    if compañia == "NVDA":
        valor_acciones=156.20
    
    elif compañia == "SONY":
        valor_acciones=24.16

    elif compañia == "BMW":
        valor_acciones=58.12

    valor_acciones=valor_acciones*n_acciones
    
    if moneda == "euro":
        resultado = valor_acciones

    elif moneda == "dolar":        
        resultado = valor_acciones * 1.10

    elif moneda == "libra":
        resultado = valor_acciones * 0.83


    return round(resultado, 2)


print(convertir_acciones("NVDA",10,"EURO"))
print(convertir_acciones("sony",5,"dolar"))
print(convertir_acciones("bmw",20,"libra"))