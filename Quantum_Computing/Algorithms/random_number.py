from simulator_import import QuantumCircuit


def quantum_random_bits(n):

    qc = QuantumCircuit(n)

    for qubit in range(n):

        qc.h(qubit)

    return qc.measure()


def quantum_random_integer(n):

    bits = quantum_random_bits(n)

    return int(bits, 2)


if __name__ == "__main__":

    print("Random binary number:")
    print(quantum_random_bits(8))

    print("Random integer:")
    print(quantum_random_integer(8))