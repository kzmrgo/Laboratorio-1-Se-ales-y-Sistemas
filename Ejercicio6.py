# 6) Dibuje las siguientes funciones: grafica de una onda coseno (especifique la frecuencia), 
# la funcion ex ·sin(x), x3, 1 x en el rango de [−10, 10]

import numpy as np
import matplotlib.pyplot as plt

# Crear el rango de valores de x de -10 a 10
x = np.linspace(-10, 10, 2000)

# Definir las funciones
y1 = np.cos(x)
y2 = np.exp(x) * np.sin(x)
y3 = x**3

# Para 1/x, evitar división por cero
y4 = np.where(x != 0, 1/x, np.nan)

# Crear la figura con subplots (2 filas, 2 columnas)
plt.figure(figsize=(12, 10))

# Gráfica 1: cos(x)
plt.subplot(2, 2, 1)
plt.plot(x, y1, 'b-', linewidth=2)
plt.title('Función Coseno: cos(x)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)

# Gráfica 2: e^x * sin(x)
plt.subplot(2, 2, 2)
plt.plot(x, y2, 'r-', linewidth=2)
plt.title('Función: $e^x \cdot sin(x)$')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)

# Gráfica 3: x^3
plt.subplot(2, 2, 3)
plt.plot(x, y3, 'g-', linewidth=2)
plt.title('Función Cúbica: $x^3$')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)

# Gráfica 4: 1/x
plt.subplot(2, 2, 4)
plt.plot(x, y4, 'm-', linewidth=2)
plt.title('Función Recíproca: $1/x$')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)
plt.ylim(-10, 10) 

plt.tight_layout()
plt.show()