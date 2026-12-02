def allocated_qubits(circuit):

    return circuit.num_qubits


def active_qubits(circuit):

    qubits = set()

    for operation in circuit.history:

        qubits.update(operation[1:])

    return len(qubits)


def unused_qubits(circuit):

    return (
        allocated_qubits(circuit)
        - active_qubits(circuit)
    )


def statevector_memory(circuit):

    # complex128 uses 16 bytes per amplitude

    return 16 * 2**circuit.num_qubits


def full_operator_memory(circuit):

    return 16 * 4**circuit.num_qubits