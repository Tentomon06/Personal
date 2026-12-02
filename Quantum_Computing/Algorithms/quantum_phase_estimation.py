import numpy as np

from quantum_fourier_transform import inverse_qft


def phase_estimation(unitary, eigenstate, precision=4):

    unitary = np.asarray(unitary, dtype=complex)

    eigenstate = np.asarray(eigenstate, dtype=complex)

    dimension = len(eigenstate)

    N = 2**precision

    if unitary.shape != (dimension, dimension):

        raise ValueError("Incompatible unitary dimension")

    if not np.allclose(
        unitary.conj().T @ unitary,
        np.eye(dimension)
    ):

        raise ValueError("Operator must be unitary")

    eigenstate /= np.linalg.norm(eigenstate)

    # Simulate controlled powers of the unitary

    state = np.zeros((N, dimension), dtype=complex)

    current = eigenstate.copy()

    for k in range(N):

        state[k] = current / np.sqrt(N)

        current = unitary @ current

    # Apply inverse QFT to counting register

    for column in range(dimension):

        state[:, column] = inverse_qft(
            state[:, column]
        )

    probabilities = np.sum(
        np.abs(state)**2,
        axis=1
    )

    probabilities /= probabilities.sum()

    result = np.random.choice(
        N,
        p=probabilities
    )

    return result / N


if __name__ == "__main__":

    phase = 0.375

    unitary = np.array([
        [1, 0],
        [0, np.exp(2j * np.pi * phase)]
    ])

    eigenstate = np.array([0, 1], dtype=complex)

    estimate = phase_estimation(
        unitary,
        eigenstate,
        precision=4
    )

    print("Actual phase:", phase)

    print("Estimated phase:", estimate)