import numpy as np


def pure_density_matrix(state):

    state = np.asarray(state, dtype=complex)

    norm = np.linalg.norm(state)

    if norm == 0:

        raise ValueError("Invalid quantum state")

    state = state / norm

    return np.outer(state, state.conj())


def mixed_density_matrix(states, probabilities):

    probabilities = np.asarray(
        probabilities,
        dtype=float
    )

    if len(states) != len(probabilities):

        raise ValueError("Mismatched inputs")

    if np.any(probabilities < 0):

        raise ValueError("Negative probability")

    if not np.isclose(probabilities.sum(), 1):

        raise ValueError("Probabilities must sum to one")

    rho = np.zeros(
        (len(states[0]), len(states[0])),
        dtype=complex
    )

    for state, probability in zip(states, probabilities):

        rho += probability * pure_density_matrix(state)

    return rho


def is_density_matrix(rho):

    rho = np.asarray(rho)

    if rho.ndim != 2 or rho.shape[0] != rho.shape[1]:

        return False

    hermitian = np.allclose(rho, rho.conj().T)

    normalized = np.isclose(np.trace(rho), 1)

    positive = np.all(
        np.linalg.eigvalsh(rho) >= -1e-10
    )

    return hermitian and normalized and positive


def purity(rho):

    return np.real(np.trace(rho @ rho))


def probabilities(rho):

    return np.real(np.diag(rho))


def apply_unitary(rho, U):

    return U @ rho @ U.conj().T