def circuit_depth(circuit):

    depths = [0] * circuit.num_qubits

    for operation in circuit.history:

        qubits = operation[1:]

        layer = max(
            depths[q] for q in qubits
        ) + 1

        for qubit in qubits:

            depths[qubit] = layer

    return max(depths, default=0)


def circuit_layers(circuit):

    depths = [0] * circuit.num_qubits

    layers = {}

    for operation in circuit.history:

        qubits = operation[1:]

        layer = max(
            depths[q] for q in qubits
        ) + 1

        for qubit in qubits:

            depths[qubit] = layer

        layers.setdefault(layer, []).append(operation)

    return layers