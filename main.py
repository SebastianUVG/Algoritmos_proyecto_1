import sys
import time
from pathlib import Path
import yaml
import numpy as np
import matplotlib.pyplot as plt

from turing_machine import TuringMachine, load_yaml_file


def run_single_simulation(tm, input_string):
    tm.reset()
    tm.load_input(input_string)

    start = time.perf_counter()
    result = tm.run()
    end = time.perf_counter()

    execution_time = end - start

    print("=" * 60)
    print(f"Input: {input_string}")
    print(f"Accepted: {result.get('accepted')}")
    print(f"Steps: {result.get('steps')}")
    print(f"Execution time: {execution_time:.8f} seconds")
    print("IDs:")
    for idd in result.get('ids', []):
        print(idd)

    return len(input_string), execution_time


def empirical_analysis(tm, inputs):
    sizes = []
    times = []

    print("\n=== Running Empirical Analysis ===\n")

    for s in inputs:
        size, exec_time = run_single_simulation(tm, s)
        sizes.append(size)
        times.append(exec_time)

    # Scatter plot
    plt.figure()
    plt.scatter(sizes, times)
    plt.xlabel("Input Size (n)")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Execution Time vs Input Size")
    plt.show()

    # Polynomial regression (degree 2 as example)
    coeffs = np.polyfit(sizes, times, 2)
    poly = np.poly1d(coeffs)

    print("\nPolynomial Regression (degree 2):")
    print(poly)

    print("\nApproximate Empirical Complexity:")
    print("T(n) ≈ {:.5e}n² + {:.5e}n + {:.5e}".format(*coeffs))


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <yaml_file>")
        sys.exit(1)

    yaml_path = sys.argv[1]

    if not Path(yaml_path).exists():
        print(f"File {yaml_path} does not exist.")
        sys.exit(1)

    data = load_yaml_file(yaml_path)
    tm = TuringMachine.from_yaml(data)

    print("Choose mode:")
    print("1 - Run simulation_strings from YAML")
    print("2 - Manual input")
    print("3 - Empirical analysis (measure times)")
    choice = input("Option: ")

    if choice == "1":
        sim_strings = data.get('simulation_strings', [])
        for s in sim_strings:
            run_single_simulation(tm, s)

    elif choice == "2":
        user_input = input("Enter input string: ")
        run_single_simulation(tm, user_input)

    elif choice == "3":
        sim_strings = data.get('simulation_strings', [])
        if not sim_strings:
            print("No simulation_strings found in YAML.")
            return
        empirical_analysis(tm, sim_strings)

    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()