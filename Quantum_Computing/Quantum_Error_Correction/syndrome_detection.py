import numpy as np

from error_injection import apply_pauli


def measure_stabilizer(state, stabilizer):

    transformed = apply_pauli(state, stabilizer)

    # Project onto positive and negative eigenspaces

    positive = (state + transformed) / 2

    negative = (state - transformed) / 2

    p_positive = np.linalg.norm(positive)**2

    p_negative = np.linalg.norm(negative)**2

    probabilities = np.array([
        p_positive,
        p_negative
    ])

    probabilities /= probabilities.sum()

    outcome = np.random.choice(
        [0, 1],
        p=probabilities
    )

    if outcome == 0:

        return positive / np.sqrt(p_positive), 0

    return negative / np.sqrt(p_negative), 1


def detect_syndrome(state, stabilizers):

    syndrome = []

    state = state.copy()

    for stabilizer in stabilizers:

        state, outcome = measure_stabilizer(
            state,
            stabilizer
        )

        syndrome.append(outcome)

    return state, tuple(syndrome)