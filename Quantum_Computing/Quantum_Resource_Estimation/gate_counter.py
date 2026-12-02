from collections import Counter


def count_gates(circuit):

    return dict(
        Counter(
            operation[0]
            for operation in circuit.history
        )
    )


def total_gate_count(circuit):

    return len(circuit.history)


def single_qubit_gate_count(circuit):

    return sum(
        len(operation) == 2
        for operation in circuit.history
    )


def two_qubit_gate_count(circuit):

    return sum(
        len(operation) == 3
        for operation in circuit.history
    )