# Actividad 2.2, pasar a funciones estrictas los ejercicios 1-3 y el 9 de la 2.1
# Vamos a definir los tipos de entreda  los de salida
# En caso del de los primeros, devolvemos true o false



nota = int(input("Ingrese una nota: "))

match nota:
    case x if x < 5:
        print("Supenso")
    case x if x < 7:   
        print("Aprobado")
    case x if x < 9:
        print("Notable")
    case x if x <= 10:
        print("Sobresaliente")