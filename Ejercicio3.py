# 3) Programe un algoritmo donde el usuario digite un número que busque un determinado valor dentro del vector; 
# si lo encuentra, muestre la posición donde se encuentra ese número, en caso de que no exista
#  ese valor dentro del vector el programa debe mostrarle al usuario que no lo encontró.

import numpy as np

# 1) Crear un vector de unos de tamaño 4000
print("1) Creando un vector de unos de tamaño 4000...")
vector = np.ones(4000)
print(f"Vector de unos creado: {vector[:10]}...")  # Mostrar primeros 10 elementos

# 2) Llenar el vector anterior con valores aleatorios del 1 al 4000
print("\n2) Llenando el vector con valores aleatorios del 1 al 4000...")
vector = np.random.randint(1, 4001, 4000)
print("Vector llenado exitosamente")
print(f"Primeros 10 elementos: {vector[:10]}")

# 3) Algoritmo de búsqueda
print("\n3) Búsqueda de número en el vector")

def buscar_numero(vector, num):
    posiciones = np.where(vector == num)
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