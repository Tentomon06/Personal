import numpy as np


def pure_state_fidelity(state_1, state_2):

    state_1 = np.asarray(state_1, dtype=complex)

    state_2 = np.asarray(state_2, dtype=complex)

    state_1 /= np.linalg.norm(state_1)

    state_2 /= np.linalg.norm(state_2)

    return float(
        np.clip(
            abs(np.vdot(state_1, state_2))**2,
            0,
            1
        )
    )


def state_density_fidelity(state, rho):

    state = np.asarray(state, dtype=complex)

    state /= np.linalg.norm(state)

    value = np.real(
        state.conj().T @ rho @ state
    )

    return float(np.clip(value, 0, 1))


def matrix_square_root(matrix):

    eigenvalues, eigenvectors = np.linalg.eigh(matrix)

    eigenvalues = np.clip(eigenvalues, 0, None)

    return (
        eigenvectors
        @ np.diag(np.sqrt(eigenvalues))
        @ eigenvectors.conj().T
    )


def density_fidelity(rho, sigma):

    sqrt_rho = matrix_square_root(rho)

    intermediate = sqrt_rho @ sigma @ sqrt_rho

    intermediate = (
        intermediate + intermediate.conj().T
    ) / 2

    root = matrix_square_root(intermediate)

    value = np.real(np.trace(root))**2

    return float(np.clip(value, 0, 1))