from datos import personajes

def ejercicio1():
    lista = [p["nombre"] for p in personajes if p["vivo"]==True and "Cuerpo de Exploracion" in p["afiliacion"]]
    print(lista)

def ejercicio2():
    lista = [p["nombre"] for p in personajes if "Cuerpo de Exploracion" in p["afiliacion"] and "Sigilo" in p["habilidades"] and "Supervivencia" in p["habilidades"] ]
    print(lista)
    

def ejercicio3():
    lista = [f"Nombre: {p['nombre']}, Afiliacion: {p['afiliacion']}" for p in personajes if "Cuerpo de Exploracion" not in p["afiliacion"]]
    print(lista)


def ejercicio4():
    lista = [f"{p['nombre']} ({p['afiliacion']})" for p in personajes if p["registro_combate"]["misiones_completadas"]>=20]
    print(lista)


def ejercicio5():
    lista = [f"{p['nombre']} {p['estatura']*100}cm" for p in personajes if p["estatura"]>1.70]
    print(lista)


def ejercicio6():
    lista = [h for p in personajes for h in p["habilidades"]]
    print(lista)

def ejercicio7():
    lista = [p["nombre"] for p in personajes  if p["registro_combate"]["titanes_solo"]+p["registro_combate"]["titanes_equipo"]>=5]
    print(lista)

def ejercicio8():
    lista = [f"{p["nombre"]} {p["registro_combate"]["titanes_solo"]+p["registro_combate"]["titanes_equipo"]}"  for p in personajes]
    print(lista)

def ejercicio9():

    contador=0
    lista = [p["estatura"] for p in personajes]

    for p in personajes:
        contador=contador+1
       
    media=sum(lista)/contador 

    print(media)
    