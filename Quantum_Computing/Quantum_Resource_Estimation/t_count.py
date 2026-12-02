def t_count(circuit):

    return sum(
        operation[0] in ("T", "TDG")
        for operation in circuit.history
    )


def t_depth(circuit):

    depths = [0] * circuit.num_qubits

    for operation in circuit.history:

        name = operation[0]

        qubits = operation[1:]

        layer = max(
            depths[q] for q in qubits
        )

        if name in ("T", "TDG"):

            layer += 1

        for qubit in qubits:

            depths[qubit] = layer

    return max(depths, default=0)