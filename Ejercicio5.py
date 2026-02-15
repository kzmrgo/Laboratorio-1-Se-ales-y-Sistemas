# 5) Escribir una funcion que convierta una longitud dada en metros a kilometros, millas y yardas.

def convertir_longitud(metros):
    kilometros = metros / 1000
    millas = metros / 1609.34
    yardas = metros * 1.09361
    return kilometros, millas, yardas

# Aplicación 
metros = float(input("Ingresa la longitud en metros: "))
km, mi, yd = convertir_longitud(metros)
print(f"{metros} metros equivale a {km} kilómetros, {mi} millas y {yd} yardas.")