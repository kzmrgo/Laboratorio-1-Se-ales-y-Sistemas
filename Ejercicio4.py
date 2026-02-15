# 4) Escribe un programa que solicite al usuario un nuumero entero positivo y lo invierta utilizando un ciclo while.
# Ejemplo: Entrada 1245, salida 5421


# Solicitar el número al usuario

try:
    numero = int(input("Ingresa un número para invertir: "))
    numero_original = numero
    numero_invertido = 0
    
    # Invertir el número usando while
    while numero > 0:
        digito = numero % 10  # Obtener el último dígito
        numero_invertido = numero_invertido * 10 + digito  # Agregarlo al número invertido
        numero = numero // 10  # Eliminar el último dígito del número original
    
    print(f"Número original: {numero_original}")
    print(f"Número invertido: {numero_invertido}")
    
except ValueError:
    print("Error: Debes ingresar un número válido")