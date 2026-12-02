import numpy as np

from decoder import correct_error


STABILIZERS = [
    "ZZIIIIIII",
    "IZZIIIIII",
    "IIIZZIIII",
    "IIIIZZIII",
    "IIIIIIZZI",
    "IIIIIIIZZ",
    "XXXXXXIII",
    "IIIXXXXXX"
]


def logical_basis():

    ghz_plus = np.zeros(8, dtype=complex)

    ghz_minus = np.zeros(8, dtype=complex)

    ghz_plus[0] = 1 / np.sqrt(2)
    ghz_plus[7] = 1 / np.sqrt(2)

    ghz_minus[0] = 1 / np.sqrt(2)
    ghz_minus[7] = -1 / np.sqrt(2)

    zero = np.kron(
        np.kron(ghz_plus, ghz_plus),
        ghz_plus
    )

    one = np.kron(
        np.kron(ghz_minus, ghz_minus),
        ghz_minus
    )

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