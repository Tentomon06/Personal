import numpy as np

from simulator_import import QuantumCircuit, X, Z


def teleport(alpha, beta):

    state = np.array([alpha, beta], dtype=complex)

    norm = np.linalg.norm(state)

    if norm == 0:

        raise ValueError("Invalid quantum state")

    state = state / norm

    qc = QuantumCircuit(3)

    # Alice's unknown state

    qc.state = np.kron(
        state,
        np.array([1, 0, 0, 0], dtype=complex)
    )

    # Generate Bell pair

    qc.h(1)
    qc.cnot(1, 2)

    # Bell measurement preparation

    qc.cnot(0, 1)
    qc.h(0)

    # Measure Alice's two qubits

    branches = qc.state.reshape(4, 2)

    probabilities = np.sum(
        np.abs(branches)**2,
        axis=1
    )

    outcome = np.random.choice(
        4,
        p=probabilities
    )

    bob_state = (
        branches[outcome]
        / np.sqrt(probabilities[outcome])
    )

    m0 = outcome // 2
    m1 = outcome % 2

    # Classical correction

    if m1 == 1:

        bob_state = X @ bob_state

    if m0 == 1:

        bob_state = Z @ bob_state

    fidelity = abs(
        np.vdot(state, bob_state)
    )**2

    print("Original state:", state)

    print("Measurement:", f"{m0}{m1}")

    print("Teleported state:", bob_state)

    print("Fidelity:", fidelity)

    return bob_state


if __name__ == "__main__":

    teleport(
        np.sqrt(0.3),
        1j * np.sqrt(0.7)
    )