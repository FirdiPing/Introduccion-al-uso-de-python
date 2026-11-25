""" Cadena de Tuplas """
resultado = [(serie["titulo"], reseña["nota"]) for serie in series for reseña in serie["reseñas"]if reseña["usuario"] == "Elena"]

""" Cadena de carácteres """
resultado = [f"La serie {serie['titulo']} tiene {len(serie['reseñas'])} reseñas" for serie in series]

""" Diccionario """
resultado = [{"clave1": valor1, "clave2": valor2} for elemento in lista]


"""Funciones básicas"""
notas = [7, 8, 9, 10]

len(notas)       # 4
sum(notas)       # 34
max(notas)       # 10
min(notas)       # 7
sorted(notas)    # [7, 8, 9, 10]
round(8.567, 2)  # 8.57

"""Funciones para trabajar con listas"""
frutas = ["manzana", "pera"]

frutas.append("uva")
frutas.remove("pera")

print(frutas)

"""Funciones para trabajar con cadenas"""
texto = "Hola Mundo"

texto.lower()                 # "hola mundo"
texto.upper()                 # "HOLA MUNDO"
texto.replace("Hola", "Adiós") # "Adiós Mundo"
texto.split()                 # ["Hola", "Mundo"]


