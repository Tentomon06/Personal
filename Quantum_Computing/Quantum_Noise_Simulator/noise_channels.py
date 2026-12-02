import numpy as np


def validate_probability(p):

    if not 0 <= p <= 1:

        raise ValueError("Probability must be between 0 and 1")


def validate_kraus(operators):

    dimension = operators[0].shape[0]

    total = np.zeros(
        (dimension, dimension),
        dtype=complex
    )

    for E in operators:

        total += E.conj().T @ E

    return np.allclose(
        total,
        np.eye(dimension)
    )


def apply_channel(rho, operators):

    if not validate_kraus(operators):

        raise ValueError("Invalid Kraus operators")

    result = np.zeros_like(
        rho,
        dtype=complex
    )

    for E in operators:

        result += E @ rho @ E.conj().T

    return result


def bit_flip_channel(rho, p):

    validate_probability(p)

    I = np.eye(2, dtype=complex)

    X = np.array([
        [0, 1],
        [1, 0]
    ], dtype=complex)

    operators = [
        np.sqrt(1 - p) * I,
        np.sqrt(p) * X
    ]

    return apply_channel(rho, operators)


def phase_flip_channel(rho, p):

    validate_probability(p)

    I = np.eye(2, dtype=complex)

    Z = np.diag([1, -1])

    operators = [
        np.sqrt(1 - p) * I,
        np.sqrt(p) * Z
    ]

    return apply_channel(rho, operators)