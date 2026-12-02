DEFAULT_GATE_TIMES = {
    "I": 0,
    "X": 20,
    "Y": 20,
    "Z": 20,
    "H": 20,
    "S": 20,
    "T": 20,
    "RX": 20,
    "RY": 20,
    "RZ": 20,
    "CNOT": 200,
    "CZ": 200
}


def estimate_runtime(circuit, gate_times=None):

    if gate_times is None:

        gate_times = DEFAULT_GATE_TIMES

    available = [0] * circuit.num_qubits

    for operation in circuit.history:

        name = operation[0]

        qubits = operation[1:]

        if name not in gate_times:

            raise ValueError(
                f"Missing duration for gate {name}"
            )

        start = max(
            available[q]
            for q in qubits
        )

        finish = start + gate_times[name]

        for qubit in qubits:

            available[qubit] = finish

    return max(available, default=0)


def serial_runtime(circuit, gate_times=None):

    if gate_times is None:

        gate_times = DEFAULT_GATE_TIMES

    return sum(
        gate_times[operation[0]]
        for operation in circuit.history
    )