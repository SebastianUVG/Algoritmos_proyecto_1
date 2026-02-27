import numpy as np
import matplotlib.pyplot as plt
from analisis import run_experiment

# Obtener datos
results = run_experiment("fibonacci_machine.json", 10)

n_values = np.array([r[0] for r in results])
steps = np.array([r[1] for r in results])   # Usamos pasos (más estable que tiempo)

# Ajuste polinomial grado 2 (puedes probar grado 3 también)
grado = 2
coeficientes = np.polyfit(n_values, steps, grado)

polinomio = np.poly1d(coeficientes)

# Valores ajustados
n_smooth = np.linspace(0, 10, 100)
steps_ajustados = polinomio(n_smooth)

# Mostrar ecuación
print("\nPolinomio ajustado:")
print(polinomio)

# Graficar
plt.scatter(n_values, steps, label="Datos reales")
plt.plot(n_smooth, steps_ajustados, color="red", label=f"Ajuste polinomial grado {grado}")

plt.xlabel("Tamaño de entrada (n)")
plt.ylabel("Número de pasos")
plt.title("Regresión polinomial - Máquina de Turing Fibonacci")
plt.legend()
plt.grid(True)
plt.show()