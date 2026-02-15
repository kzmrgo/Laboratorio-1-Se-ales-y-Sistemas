# 2) Llenar el vector anterior con valores aleatorios del 1 al 4000

import numpy as np

# Vector de 4000 elementos con valores aleatorios entre 1 y 4000
vector = np.random.randint(1, 4001, 4000)

print("Vector creado")

def buscar_numero(vector, num):
    posiciones = np.where(vector == num)[0]
    if len(posiciones) > 0:
        return f"El número {num} se encuentra en la posición {posiciones[0]}"
    else:
        return f"El número {num} no se encuentra en el vector"

# Ejemplo
try:
    num_a_buscar = int(input("Ingresa el número que deseas buscar: "))
    resultado = buscar_numero(vector, num_a_buscar)
    print(resultado)
except ValueError:
    print("Error: Debes ingresar un número válido")