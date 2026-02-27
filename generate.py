import json


def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def generate_machine(max_n=10):

    states = []
    transitions = {}

    input_symbols = ["1"]
    tape_symbols = ["1", "_"]
    blank = "_"

    accept = "q_accept"
    reject = "q_reject"

    states.append("q0")

    # Contador de cantidad de 1s
    for i in range(1, max_n + 2):
        states.append(f"q{i}")

    # Estados de borrado y escritura
    for i in range(0, max_n + 1):
        states.append(f"q_erase{i}")
        states.append(f"q_write{i}")

    states.extend([accept, reject])

    # Contar los 1s
    transitions["q0,_"] = ["q_erase0", "_", "L"]
    transitions["q0,1"] = ["q1", "1", "R"]

    for i in range(1, max_n + 1):
        transitions[f"q{i},1"] = [f"q{i+1}", "1", "R"]
        transitions[f"q{i},_"] = [f"q_erase{i}", "_", "L"]

    # Si se pasa de max_n → reject
    transitions[f"q{max_n+1},1"] = [reject, "1", "S"]
    transitions[f"q{max_n+1},_"] = [reject, "_", "S"]

    # Borrar entrada completamente
    for i in range(0, max_n + 1):
        transitions[f"q_erase{i},1"] = [f"q_erase{i}", "_", "L"]
        transitions[f"q_erase{i},_"] = [f"q_write{i}", "_", "R"]

    # Escribir Fibonacci(n) en unaria
    for i in range(0, max_n + 1):
        fib_value = fibonacci(i)

        if fib_value == 0:
            transitions[f"q_write{i},_"] = [accept, "_", "S"]
        else:
            transitions[f"q_write{i},_"] = [f"q_write{i}_1", "1", "R"]
            states.append(f"q_write{i}_1")

            for k in range(1, fib_value):
                state_name = f"q_write{i}_{k}"
                next_state = f"q_write{i}_{k+1}"
                states.append(next_state)
                transitions[f"{state_name},_"] = [next_state, "1", "R"]

            last_state = f"q_write{i}_{fib_value}"
            transitions[f"{last_state},_"] = [accept, "1", "S"]

    machine = {
        "states": list(set(states)),
        "input_symbols": input_symbols,
        "tape_symbols": tape_symbols,
        "blank_symbol": blank,
        "initial_state": "q0",
        "accept_state": accept,
        "reject_state": reject,
        "transitions": transitions
    }

    with open("fibonacci_machine.json", "w") as f:
        json.dump(machine, f, indent=4)


generate_machine(10)