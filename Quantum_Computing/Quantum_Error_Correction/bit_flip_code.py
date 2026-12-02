import numpy as np

from decoder import correct_error


STABILIZERS = [
    "ZZI",
    "IZZ"
]


def encode(alpha, beta):

    norm = np.sqrt(
        abs(alpha)**2 + abs(beta)**2
    )

    if norm == 0:

        raise ValueError("Invalid quantum state")

    state = np.zeros(8, dtype=complex)

    state[0] = alpha / norm

    state[7] = beta / norm

    return state


def correct(state):

    return correct_error(
        state,
        STABILIZERS,
        ["X"]
    )


def decode(state):

    return np.array([
        state[0],
        state[7]
    ])