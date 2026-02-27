import json
import time


class TuringMachine:

    def __init__(self, config, input_string):

        # Componentes formales
        self.states = config["states"]
        self.input_symbols = config["input_symbols"]
        self.tape_symbols = config["tape_symbols"]
        self.blank_symbol = config["blank_symbol"]
        self.initial_state = config["initial_state"]
        self.accept_state = config["accept_state"]
        self.reject_state = config["reject_state"]
        self.transitions = config["transitions"]

        self.validate_input(input_string)

        # Inicialización
        self.current_state = self.initial_state
        self.head_position = 0
        self.tape = list(input_string) if input_string else [self.blank_symbol]
        self.steps = 0

    # Validar cadena de entrada
    def validate_input(self, input_string):
        for symbol in input_string:
            if symbol not in self.input_symbols:
                raise ValueError(f"Símbolo inválido en la entrada: {symbol}")

    
    # Ejecutar un paso
    def step(self):

        current_symbol = self.tape[self.head_position]
        key = f"{self.current_state},{current_symbol}"

        if key not in self.transitions:
            self.current_state = self.reject_state
            return False

        new_state, write_symbol, direction = self.transitions[key]

        # Escribir símbolo
        self.tape[self.head_position] = write_symbol

        # Mover cabeza
        if direction == "R":
            self.head_position += 1
            if self.head_position >= len(self.tape):
                self.tape.append(self.blank_symbol)

        elif direction == "L":
            self.head_position -= 1
            if self.head_position < 0:
                self.tape.insert(0, self.blank_symbol)
                self.head_position = 0

        elif direction == "S":
            pass
        else:
            raise ValueError("Dirección inválida")

        self.current_state = new_state
        self.steps += 1

        return True

    
    # Ejecutar máquina completa
    def run(self, max_steps=100000, show_steps=True):

        start_time = time.time()

        if show_steps:
            print("\n--- Configuración inicial ---")
            self.print_configuration()

        while (
            self.current_state != self.accept_state
            and self.current_state != self.reject_state
            and self.steps < max_steps
        ):
            if not self.step():
                break

            if show_steps:
                self.print_configuration()

        end_time = time.time()
        execution_time = end_time - start_time

        if show_steps:
            print("\n--- Resultado final ---")
            self.print_configuration()
            print(f"Estado final: {self.current_state}")
            print(f"Total de pasos: {self.steps}")
            print(f"Tiempo de ejecución: {execution_time:.6f} segundos")

        return {
            "estado_final": self.current_state,
            "cinta_final": "".join(self.tape),
            "pasos": self.steps,
            "tiempo": execution_time
        }

    
    # Mostrar configuración
    def print_configuration(self):
        tape_str = "".join(self.tape)
        head_indicator = " " * self.head_position + "^"

        print(f"Estado: {self.current_state}")
        print(f"Posición cabeza: {self.head_position}")
        print(tape_str)
        print(head_indicator)
        print("-" * 50)



# Cargar archivo json
def load_machine(filename):
    with open(filename, "r") as file:
        return json.load(file)



# Programa principal
def main():

    print("Maquina de turing\n")

    filename = input("Archivo de configuración (JSON): ")
    config = load_machine(filename)

    input_string = input("Cadena de entrada: ")

    show = input("¿Mostrar pasos? (s/n): ").lower()
    show_steps = True if show == "s" else False

    tm = TuringMachine(config, input_string)
    resultado = tm.run(show_steps=show_steps)

    if not show_steps:
        print("\n    Resultado    ")
        print(f"Estado final: {resultado['estado_final']}")
        print(f"Pasos: {resultado['pasos']}")
        print(f"Tiempo: {resultado['tiempo']:.6f} segundos")


main()