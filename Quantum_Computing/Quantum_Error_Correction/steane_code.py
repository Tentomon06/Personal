import numpy as np

from decoder import correct_error


STABILIZERS = [
    "IIIXXXX",
    "IXXIIXX",
    "XIXIXIX",
    "IIIZZZZ",
    "IZZIIZZ",
    "ZIZIZIZ"
]


def logical_basis():

    generators = [
        "0001111",
        "0110011",
        "1010101"
    ]

    codewords = {0}

    for generator in generators:

        value = int(generator, 2)

        codewords |= {
            word ^ value
            for word in codewords
        }

    zero = np.zeros(128, dtype=complex)

    one = np.zeros(128, dtype=complex)

    for word in codewords:

        zero[word] = 1 / np.sqrt(8)

        one[word ^ 127] = 1 / np.sqrt(8)

    return zero, one


def encode(alpha, beta):

    norm = np.sqrt(
        abs(alpha)**2 + abs(beta)**2
    )

    if norm == 0:

        raise ValueError("Invalid quantum state")

    zero, one = logical_basis()

    return (
        alpha * zero + beta * one
    ) / norm


def correct(state):

    return correct_error(
        state,
        STABILIZERS,
        ["X", "Y", "Z"]
    )


def decode(state):

    zero, one = logical_basis()

    return np.array([
        np.vdot(zero, state),
        np.vdot(one, state)
    ])