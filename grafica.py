import matplotlib.pyplot as plt
from analisis import run_experiment

# Obtener datos
results = run_experiment("fibonacci_machine.json", 20)

# Separar datos
n_values = [r[0] for r in results]
times = [r[2] for r in results]

# Crear diagrama de dispersión
plt.scatter(n_values, times)

plt.xlabel("Tamaño de entrada (n)")
plt.ylabel("Tiempo de ejecución (segundos)")
plt.title("Diagrama de dispersión - Tiempo vs Tamaño de entrada")

plt.grid(True)
plt.show()