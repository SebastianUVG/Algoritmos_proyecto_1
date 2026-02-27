from turing_machine import TuringMachine, load_machine


def run_experiment(filename, max_n=10):

    config = load_machine(filename)

    results = []

    for n in range(0, max_n + 1):

        input_string = "1" * n

        tm = TuringMachine(config, input_string)

        resultado = tm.run(show_steps=False)

        steps = resultado["pasos"]
        execution_time = resultado["tiempo"]

        results.append((n, steps, execution_time))

        print(f"n={n} | pasos={steps} | tiempo={execution_time:.10f}")

    return results


run_experiment("fibonacci_machine.json", 20)