import numpy as np
import matplotlib.pyplot as plt
from turing_machine import TuringMachine, load_machine


# Cargar configuración
config = load_machine("fibonacci_machine.json")

max_n = 10
results = []

# Ejecutar máquina directamente
for n in range(0, max_n + 1):

    input_string = "1" * n
    tm = TuringMachine(config, input_string)

    resultado = tm.run(show_steps=False)

    steps = resultado["pasos"]
    results.append((n, steps))

    print(f"n={n} | pasos={steps}")


# Separar datos
n_values = np.array([r[0] for r in results])
steps = np.array([r[1] for r in results])

# Ajuste polinomial
grado = 2
coeficientes = np.polyfit(n_values, steps, grado)
polinomio = np.poly1d(coeficientes)

n_smooth = np.linspace(0, max_n, 100)
steps_ajustados = polinomio(n_smooth)

print("\nPolinomio ajustado:")
print(polinomio)

# Graficar
plt.scatter(n_values, steps, label="Datos reales")
plt.plot(n_smooth, steps_ajustados, color="red",
         label=f"Ajuste polinomial grado {grado}")

plt.xlabel("Tamaño de entrada (n)")
plt.ylabel("Número de pasos")
plt.title("Regresión polinomial - Máquina de Turing Fibonacci")
plt.legend()
plt.grid(True)
plt.show()