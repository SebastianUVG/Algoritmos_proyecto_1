# Librería utilizada para guardar la definición de la Máquina de Turing en un archivo JSON
import json



# FUNCIÓN AUXILIAR PARA CALCULAR FIBONACCI

# Esta función NO es parte de la Máquina de Turing.
# Solo se usa durante la generación de la máquina para saber
# cuántos símbolos '1' debe escribir en la cinta para cada valor de n.
def fibonacci(n):

    # Casos base de Fibonacci
    if n == 0:
        return 0
    if n == 1:
        return 1

    # Cálculo iterativo de Fibonacci
    a, b = 0, 1

    for _ in range(2, n + 1):
        a, b = b, a + b

    return b



# FUNCIÓN QUE GENERA LA MÁQUINA DE TURING

# Esta función construye automáticamente todos los estados
# y transiciones de una Máquina de Turing que calcula Fibonacci
# para entradas en notación unaria.
def generate_machine(max_n=10):

    # Lista que almacenará todos los estados de la máquina
    states = []

    # Diccionario que almacenará todas las transiciones
    transitions = {}

    # DEFINICIÓN DE LOS ALFABETOS

    # Alfabeto de entrada (Σ)
    # La entrada solo puede contener '1'
    input_symbols = ["1"]

    # Alfabeto de la cinta (Γ)
    tape_symbols = ["1", "_"]

    # Símbolo blanco de la cinta
    blank = "_"

    # ESTADOS ESPECIALES 

    # Estado de aceptación
    accept = "q_accept"

    # Estado de rechazo
    reject = "q_reject"

    # ESTADO INICIAL 

    states.append("q0")

    
    # ESTADOS PARA CONTAR LA CANTIDAD DE 1 EN LA ENTRADA
    
    # Cada estado qi representa que se han leído i símbolos '1'

    for i in range(1, max_n + 2):
        states.append(f"q{i}")

    
    # ESTADOS PARA BORRAR LA ENTRADA Y ESCRIBIR EL RESULTADO
    

    for i in range(0, max_n + 1):

        # Estado encargado de borrar la entrada
        states.append(f"q_erase{i}")

        # Estado encargado de escribir Fibonacci(i)
        states.append(f"q_write{i}")

    # Agregar estados finales
    states.extend([accept, reject])

    
    # TRANSICIONES PARA CONTAR LOS '1'
    

    # Caso especial: entrada vacía (n = 0)
    transitions["q0,_"] = ["q_erase0", "_", "L"]

    # Si el primer símbolo es 1, avanzar al estado q1
    transitions["q0,1"] = ["q1", "1", "R"]

    # Contar los símbolos '1'
    for i in range(1, max_n + 1):

        # Si se lee un '1', avanzar al siguiente estado de conteo
        transitions[f"q{i},1"] = [f"q{i+1}", "1", "R"]

        # Si se encuentra un blanco, significa que terminamos de contar
        transitions[f"q{i},_"] = [f"q_erase{i}", "_", "L"]

    
    # CONTROL DE ENTRADAS MAYORES A max_n
    

    transitions[f"q{max_n+1},1"] = [reject, "1", "S"]
    transitions[f"q{max_n+1},_"] = [reject, "_", "S"]

    
    # FASE DE BORRADO DE LA ENTRADA
    

    for i in range(0, max_n + 1):

        # Mientras encuentre '1', lo borra y se mueve a la izquierda
        transitions[f"q_erase{i},1"] = [f"q_erase{i}", "_", "L"]

        # Cuando encuentra blanco, pasa a escribir Fibonacci(i)
        transitions[f"q_erase{i},_"] = [f"q_write{i}", "_", "R"]

    
    # FASE DE ESCRITURA DE FIBONACCI
    

    for i in range(0, max_n + 1):

        # Calcular Fibonacci(i)
        fib_value = fibonacci(i)

        # Caso especial: Fibonacci = 0
        if fib_value == 0:

            # No se escribe nada y la máquina acepta
            transitions[f"q_write{i},_"] = [accept, "_", "S"]

        else:

            # Escribir el primer símbolo '1'
            transitions[f"q_write{i},_"] = [f"q_write{i}_1", "1", "R"]

            states.append(f"q_write{i}_1")

            # Crear estados para escribir el resto de los '1'
            for k in range(1, fib_value):

                state_name = f"q_write{i}_{k}"
                next_state = f"q_write{i}_{k+1}"

                states.append(next_state)

                transitions[f"{state_name},_"] = [next_state, "1", "R"]

            # Última transición: terminar en estado de aceptación
            last_state = f"q_write{i}_{fib_value}"

            transitions[f"{last_state},_"] = [accept, "_", "S"]

    
    # CONSTRUCCIÓN FINAL DE LA MÁQUINA
    

    machine = {

        # Conjunto de estados Q
        "states": list(set(states)),

        # Alfabeto de entrada
        "input_symbols": input_symbols,

        # Alfabeto de la cinta
        "tape_symbols": tape_symbols,

        # Símbolo blanco
        "blank_symbol": blank,

        # Estado inicial
        "initial_state": "q0",

        # Estado de aceptación
        "accept_state": accept,

        # Estado de rechazo
        "reject_state": reject,

        # Función de transición δ
        "transitions": transitions
    }

    
    # GUARDAR LA MÁQUINA EN UN ARCHIVO JSON
    

    with open("fibonacci_machine.json", "w") as f:

        json.dump(machine, f, indent=4)



# GENERAR LA MÁQUINA

# En este caso se genera una máquina que funciona
# para entradas hasta n = 10
generate_machine(10)