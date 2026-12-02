import numpy as np


class Qubit:

    def __init__(self, alpha=1, beta=0):
        
        self.state = np.array([alpha, beta], dtype=complex)

        # Normalize the quantum state
        norm = np.linalg.norm(self.state)

        if norm == 0:
            raise ValueError("Invalid quantum state")

        self.state = self.state / norm

    def probabilities(self):

        return np.abs(self.state)**2

    def apply_gate(self, gate):

        if gate.shape != (2, 2):
            raise ValueError("Invalid gate dimensions")

        if not np.allclose(gate.conj().T @ gate, np.eye(2)):
            raise ValueError("Gate must be unitary")

        self.state = gate @ self.state

    def measure(self):

        probabilities = self.probabilities()

        # Randomly measure
        outcome = np.random.choice([0, 1], p=probabilities)

        # Collapse the quantum state
        if outcome == 0:
            self.state = np.array([1, 0], dtype=complex)
        else:
            self.state = np.array([0, 1], dtype=complex)

        return outcome

    def reset(self):

        # Reset the qubit to the ground state
        self.state = np.array([1, 0], dtype=complex)

    def display(self):

        print("Quantum State:", self.state)
        print("Probabilities:", self.probabilities())