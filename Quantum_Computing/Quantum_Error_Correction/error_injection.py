import numpy as np


I = np.eye(2, dtype=complex)

X = np.array([
    [0, 1],
    [1, 0]
], dtype=complex)

Y = np.array([
    [0, -1j],
    [1j, 0]
], dtype=complex)

Z = np.diag([1, -1]).astype(complex)


PAULI = {
    "I": I,
    "X": X,
    "Y": Y,
    "Z": Z
}


def apply_pauli(state, pauli_string):

    n = len(pauli_string)

    if len(state) != 2**n:

        raise ValueError("Invalid state dimension")

    tensor = state.reshape([2] * n)

    for axis, symbol in enumerate(pauli_string):

        operator = PAULI[symbol]

        tensor = np.tensordot(
            operator,
            tensor,
            axes=(1, axis)
        )

        tensor = np.moveaxis(tensor, 0, axis)

    return tensor.reshape(-1)


def inject_error(state, qubit, error_type):

    n = int(np.log2(len(state)))

    if not 0 <= qubit < n:

        raise ValueError("Invalid qubit index")

    if error_type not in PAULI:

        raise ValueError("Invalid error type")

    symbols = ["I"] * n

    symbols[qubit] = error_type

    return apply_pauli(
        state,
        "".join(symbols)
    )


def random_error(state):

    n = int(np.log2(len(state)))

    qubit = np.random.randint(n)

    error = np.random.choice(["X", "Y", "Z"])

    return inject_error(state, qubit, error), qubit, error