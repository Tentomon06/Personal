def logical_qubit_count(circuit, ancilla=0):

    if ancilla < 0:

        raise ValueError("Invalid ancilla count")

    return circuit.num_qubits + ancilla


def encoding_overhead(logical_qubits, code):

    code_sizes = {
        "bit_flip": 3,
        "phase_flip": 3,
        "shor": 9,
        "steane": 7
    }

    if code not in code_sizes:

        raise ValueError("Unknown error correction code")

    return logical_qubits * code_sizes[code]