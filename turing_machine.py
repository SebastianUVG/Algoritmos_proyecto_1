import json
import time


# Clase que implementa un simulador de Máquina de Turing determinista de una sola cinta
class TuringMachine:

    def __init__(self, config, input_string):

        
        # COMPONENTES FORMALES DE LA MT
        
        # Estos valores provienen del archivo JSON generado por generate.py
        self.states = config["states"]                 # Conjunto de estados Q
        self.input_symbols = config["input_symbols"]   # Alfabeto de entrada Σ
        self.tape_symbols = config["tape_symbols"]     # Alfabeto de la cinta Γ
        self.blank_symbol = config["blank_symbol"]     # Símbolo blanco de la cinta
        self.initial_state = config["initial_state"]   # Estado inicial q0
        self.accept_state = config["accept_state"]     # Estado de aceptación
        self.reject_state = config["reject_state"]     # Estado de rechazo
        self.transitions = config["transitions"]       # Función de transición δ

        # Validar que la cadena de entrada contenga solo símbolos válidos
        self.validate_input(input_string)

        
        # CONFIGURACIÓN INICIAL DE LA MT
        

        self.current_state = self.initial_state   # La máquina inicia en q0
        self.head_position = 0                    # La cabeza inicia en la primera celda

        # La cinta se representa como una lista de caracteres
        # Si la entrada está vacía se coloca un símbolo blanco
        self.tape = list(input_string) if input_string else [self.blank_symbol]

        self.steps = 0   # Contador de pasos (transiciones ejecutadas)


    
    # VALIDACIÓN DE LA CADENA DE ENTRADA
    
    # Verifica que cada símbolo pertenezca al alfabeto de entrada
    def validate_input(self, input_string):
        for symbol in input_string:
            if symbol not in self.input_symbols:
                raise ValueError(f"Símbolo inválido en la entrada: {symbol}")


    
    # EJECUTAR UNA TRANSICIÓN DE LA MÁQUINA
    
    def step(self):

        # Leer el símbolo actual bajo la cabeza
        current_symbol = self.tape[self.head_position]

        # Construir la clave de transición (estado actual, símbolo leído)
        # Esto corresponde a δ(q, a) en la definición formal de la MT
        key = f"{self.current_state},{current_symbol}"

        # Si no existe transición definida, la máquina entra en estado de rechazo
        if key not in self.transitions:
            self.current_state = self.reject_state
            return False

        # Obtener la transición correspondiente
        # new_state = estado al que se mueve
        # write_symbol = símbolo que se escribe en la cinta
        # direction = movimiento de la cabeza (L, R, S)
        new_state, write_symbol, direction = self.transitions[key]

        # Escribir el nuevo símbolo en la cinta
        self.tape[self.head_position] = write_symbol

        
        # MOVIMIENTO DE LA CABEZA
        

        if direction == "R":  # Movimiento a la derecha
            self.head_position += 1

            # Si la cabeza sale del tamaño actual de la cinta
            # se agrega una nueva celda con símbolo blanco
            if self.head_position >= len(self.tape):
                self.tape.append(self.blank_symbol)

        elif direction == "L":  # Movimiento a la izquierda
            self.head_position -= 1

            # Si se intenta mover antes del inicio de la cinta
            # se agrega un símbolo blanco al inicio
            if self.head_position < 0:
                self.tape.insert(0, self.blank_symbol)
                self.head_position = 0

        elif direction == "S":  # "Stay": la cabeza no se mueve
            pass

        else:
            raise ValueError("Dirección inválida")

        # Actualizar estado actual
        self.current_state = new_state

        # Incrementar contador de pasos
        # Cada paso corresponde a una transición de la MT
        self.steps += 1

        return True


    
    # EJECUTAR LA MÁQUINA COMPLETA
    
    def run(self, max_steps=100000, show_steps=True):

        # Tiempo inicial para medir ejecución real
        start_time = time.time()

        # Mostrar configuración inicial
        if show_steps:
            print("\n--- Configuración inicial ---")
            self.print_configuration()

        # La máquina continúa ejecutándose mientras:
        # - no esté en estado de aceptación
        # - no esté en estado de rechazo
        # - no haya superado el límite de pasos
        while (
            self.current_state != self.accept_state
            and self.current_state != self.reject_state
            and self.steps < max_steps
        ):
            # Ejecutar una transición
            if not self.step():
                break

            # Mostrar configuración después de cada paso
            if show_steps:
                self.print_configuration()

        # Tiempo final de ejecución
        end_time = time.time()

        execution_time = end_time - start_time

        # Mostrar resultado final
        if show_steps:
            print("\n--- Resultado final ---")
            self.print_configuration()
            print(f"Estado final: {self.current_state}")
            print(f"Total de pasos: {self.steps}")
            print(f"Tiempo de ejecución: {execution_time:.6f} segundos")
            print(f"Cadena final en cinta: {''.join(self.tape)}")

        # Retornar resultados para análisis posterior
        return {
            "estado_final": self.current_state,
            "cinta_final": "".join(self.tape),
            "pasos": self.steps,
            "tiempo": execution_time
        }


    
    # MOSTRAR CONFIGURACIÓN DE LA MÁQUINA
    
    def print_configuration(self):

        # Convertir la cinta a string
        tape_str = "".join(self.tape)

        # Crear indicador de la posición de la cabeza
        head_indicator = " " * self.head_position + "^"

        # Mostrar estado actual
        print(f"Estado: {self.current_state}")

        # Mostrar posición de la cabeza
        print(f"Posición cabeza: {self.head_position}")

        # Mostrar contenido de la cinta
        print(tape_str)

        # Mostrar indicador de posición
        print(head_indicator)

        print("-" * 50)



# CARGAR DEFINICIÓN DE LA MÁQUINA DESDE JSON

def load_machine(filename):

    # Abrir archivo JSON y cargar configuración
    with open(filename, "r") as file:
        return json.load(file)



# PROGRAMA PRINCIPAL

def main():

    print("Maquina de turing\n")

    # Solicitar archivo de configuración
    filename = input("Archivo de configuración (JSON): ")

    config = load_machine(filename)

    # Solicitar cadena de entrada
    input_string = input("Cadena de entrada: ")

    # Preguntar si se desea mostrar la simulación paso a paso
    show = input("¿Mostrar pasos? (s/n): ").lower()

    show_steps = True if show == "s" else False

    # Crear instancia de la Máquina de Turing
    tm = TuringMachine(config, input_string)

    # Ejecutar máquina
    resultado = tm.run(show_steps=show_steps)

    # Mostrar resultados resumidos si no se mostraron pasos
    if not show_steps:
        print("\n    Resultado    ")
        print(f"Estado final: {resultado['estado_final']}")
        print(f"Pasos: {resultado['pasos']}")
        print(f"Tiempo: {resultado['tiempo']:.6f} segundos")


# Ejecutar programa
main()