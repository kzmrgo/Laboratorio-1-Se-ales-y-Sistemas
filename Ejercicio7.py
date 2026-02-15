# 7) Cree y dibuje un pulso rectangular 

import numpy as np
import matplotlib.pyplot as plt

# Crear el eje de tiempo de 0 a 1
t = np.linspace(0, 1, 1000)

# Crear el pulso rectangular
# El pulso es 1 entre 0.25 y 0.75, y 0 en el resto
pulso = np.where((2*t >= 0.25) & (2*t <= 0.75), 1, 0)

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(t, pulso, 'b-', linewidth=2, label='Pulso Cuadrado')
plt.title('Pulso Cuadrado', fontsize=14)
plt.xlabel('Tiempo', fontsize=12)
plt.ylabel('Amplitud', fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend()
plt.xlim(0, 1)
plt.ylim(-0.1, 1.1)

plt.tight_layout()
plt.show()