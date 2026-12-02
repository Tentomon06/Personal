import numpy as np
from gates import I, X, Y, Z, H, S, T, RX, RY, RZ, is_unitary


class QuantumCircuit:

    def __init__(self, num_qubits):

        if num_qubits < 1:
            raise ValueError("At least one qubit is required")

        self.num_qubits = num_qubits
        self.dimension = 2**num_qubits

        self.state = np.zeros(self.dimension, dtype=complex)
        self.state[0] = 1

        self.history = []

    def validate_qubit(self, qubit):

        if not 0 <= qubit < self.num_qubits:
            raise ValueError("Invalid qubit index")

    def apply_gate(self, gate, target, name="U"):

        self.validate_qubit(target)

        if gate.shape != (2, 2):
            raise ValueError("Expected a single-qubit gate")

        if not is_unitary(gate):
            raise ValueError("Gate must be unitary")

        # Construct the full gate using tensor products
        operator = np.array([[1]], dtype=complex)

        for qubit in range(self.num_qubits):

            if qubit == target:
                operator = np.kron(operator, gate)
            else:
                operator = np.kron(operator, I)

        self.state = operator @ self.state

        self.history.append((name, target))

        return self

    # Identity Gate
    def i(self, target):
        return self.apply_gate(I, target, "I")

    # Pauli-X Gate
    def x(self, target):
        return self.apply_gate(X, target, "X")

    # Pauli-Y Gate
    def y(self, target):
        return self.apply_gate(Y, target, "Y")

    # Pauli-Z Gate
    def z(self, target):
        return self.apply_gate(Z, target, "Z")

    # Hadamard Gate
    def h(self, target):
        return self.apply_gate(H, target, "H")

    # Phase Gate
    def s(self, target):
        return self.apply_gate(S, target, "S")

    # T Gate
    def t(self, target):
        return self.apply_gate(T, target, "T")

    # Rotation Gates
    def rx(self, theta, target):
        return self.apply_gate(RX(theta), target, "RX")

    def ry(self, theta, target):
        return self.apply_gate(RY(theta), target, "RY")

    def rz(self, theta, target):
        return self.apply_gate(RZ(theta), target, "RZ")

    # General Controlled Gate
    def controlled_gate(self, gate, control, target, name="CU"):

        self.validate_qubit(control)
        self.validate_qubit(target)

        if control == target:
            raise ValueError("Control and target must be different")

        if gate.shape != (2, 2) or not is_unitary(gate):
            raise ValueError("Invalid controlled gate")

        P0 = np.array([
            [1, 0],
            [0, 0]
        ], dtype=complex)

        P1 = np.array([
            [0, 0],
            [0, 1]
        ], dtype=complex)

        operator_0 = np.array([[1]], dtype=complex)
        operator_1 = np.array([[1]], dtype=complex)

        for qubit in range(self.num_qubits):

            if qubit == control:

                operator_0 = np.kron(operator_0, P0)
                operator_1 = np.kron(operator_1, P1)

            elif qubit == target:

                operator_0 = np.kron(operator_0, I)
                operator_1 = np.kron(operator_1, gate)

            else:

                operator_0 = np.kron(operator_0, I)
                operator_1 = np.kron(operator_1, I)

        operator = operator_0 + operator_1

        self.state = operator @ self.state

        self.history.append((name, control, target))

        return self

    # Controlled-NOT Gate
    def cnot(self, control, target):

        return self.controlled_gate(X, control, target, "CNOT")

    # Controlled-Z Gate
    def cz(self, control, target):

        return self.controlled_gate(Z, control, target, "CZ")

    # SWAP Gate
    def swap(self, qubit_1, qubit_2):

        self.validate_qubit(qubit_1)
        self.validate_qubit(qubit_2)

        if qubit_1 == qubit_2:
            return self

        self.cnot(qubit_1, qubit_2)
        self.cnot(qubit_2, qubit_1)
        self.cnot(qubit_1, qubit_2)

        return self

    def probabilities(self):

        return np.abs(self.state)**2

    def measure(self):

        probabilities = self.probabilities()

        outcome = np.random.choice(
            self.dimension,
            p=probabilities
        )

        self.state = np.zeros(self.dimension, dtype=complex)
        self.state[outcome] = 1

        return format(outcome, f"0{self.num_qubits}b")

    def sample(self, shots=1000):

        probabilities = self.probabilities()

        outcomes = np.random.choice(
            self.dimension,
            size=shots,
            p=probabilities
        )

        results = {}

        for outcome in outcomes:

            bitstring = format(
                outcome,
                f"0{self.num_qubits}b"
            )

            results[bitstring] = results.get(bitstring, 0) + 1

        return results

    # Reset the quantum system
    def reset(self):

        self.state = np.zeros(self.dimension, dtype=complex)
        self.state[0] = 1
        self.history = []

        return self

    def display(self):

        print("\nQuantum State:")

        for index, amplitude in enumerate(self.state):

            bitstring = format(
                index,
                f"0{self.num_qubits}b"
            )

            probability = abs(amplitude)**2

            print(
                f"|{bitstring}>: "
                f"Amplitude = {amplitude:.6f}, "
                f"Probability = {probability:.6f}"
            )

    def display_history(self):

        print("\nCircuit History:")

        for operation in self.history:
            print(operation)