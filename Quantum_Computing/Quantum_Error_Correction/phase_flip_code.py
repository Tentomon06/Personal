import numpy as np

from decoder import correct_error


STABILIZERS = [
    "XXI",
    "IXX"
]


def logical_basis():

    plus = np.array([1, 1]) / np.sqrt(2)

    minus = np.array([1, -1]) / np.sqrt(2)

    zero = np.kron(np.kron(plus, plus), plus)

    one = np.kron(np.kron(minus, minus), minus)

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
        ["Z"]
    )


def decode(state):

    zero, one = logical_basis()

    return np.array([
        np.vdot(zero, state),
        np.vdot(one, state)
    ])