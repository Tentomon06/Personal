from simulator_import import QuantumCircuit


def deutsch_jozsa(n, function_type):

    qc = QuantumCircuit(n + 1)

    ancilla = n

    qc.x(ancilla)

    for qubit in range(n + 1):

        qc.h(qubit)

    # Oracle implementation

    if function_type == "constant_zero":

        pass

    elif function_type == "constant_one":

        qc.x(ancilla)

    elif function_type == "balanced":

        # Parity function

        for qubit in range(n):

            qc.cnot(qubit, ancilla)

    else:

        raise ValueError("Unknown function type")

    for qubit in range(n):

        qc.h(qubit)

    result = qc.measure()[:n]

    if result == "0" * n:

        return "Constant"

    return "Balanced"


if __name__ == "__main__":

    print(deutsch_jozsa(3, "constant_zero"))

    print(deutsch_jozsa(3, "constant_one"))

    print(deutsch_jozsa(3, "balanced"))