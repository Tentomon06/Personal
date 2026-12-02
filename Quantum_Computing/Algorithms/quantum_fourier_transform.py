import numpy as np


def qft_matrix(n):

    N = 2**n

    indices = np.arange(N)

    matrix = np.exp(
        2j * np.pi
        * np.outer(indices, indices)
        / N
    )

    return matrix / np.sqrt(N)


def quantum_fourier_transform(state):

    state = np.asarray(state, dtype=complex)

    n = int(np.log2(len(state)))

    if 2**n != len(state):

        raise ValueError("Invalid statevector dimension")

    return qft_matrix(n) @ state


def inverse_qft(state):

    state = np.asarray(state, dtype=complex)

    n = int(np.log2(len(state)))

    if 2**n != len(state):

        raise ValueError("Invalid statevector dimension")

    return qft_matrix(n).conj().T @ state


if __name__ == "__main__":

    state = np.array([0, 1, 0, 0], dtype=complex)

    transformed = quantum_fourier_transform(state)

    recovered = inverse_qft(transformed)

    print("Original State:", state)

    print("Fourier Transform:", transformed)

    print("Recovered State:", recovered)

    print(
        "Successful Recovery:",
        np.allclose(state, recovered)
    )