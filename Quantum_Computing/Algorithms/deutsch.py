from simulator_import import QuantumCircuit


def oracle(qc, function):

    if function == 0:

        # f(x) = 0
        pass

    elif function == 1:

        # f(x) = 1
        qc.x(1)

    elif function == 2:

        # f(x) = x
        qc.cnot(0, 1)

    elif function == 3:

        # f(x) = 1 - x
        qc.cnot(0, 1)
        qc.x(1)

    else:

        raise ValueError("Invalid function")


def deutsch(function):

    qc = QuantumCircuit(2)

    # Initialize |01>

    qc.x(1)

    # Create superposition

    qc.h(0)
    qc.h(1)

    # Apply the quantum oracle

    oracle(qc, function)

    # Quantum interference

    qc.h(0)

    result = qc.measure()

    if result[0] == "0":

        return "Constant"

    return "Balanced"


if __name__ == "__main__":

    for function in range(4):

        print(
            f"Function {function}:",
            deutsch(function)
        )