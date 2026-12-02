import numpy as np


# Identity Gate
I = np.array([
    [1, 0],
    [0, 1]
], dtype=complex)


# Pauli-X Gate
X = np.array([
    [0, 1],
    [1, 0]
], dtype=complex)


# Pauli-Y Gate
Y = np.array([
    [0, -1j],
    [1j, 0]
], dtype=complex)


# Pauli-Z Gate
Z = np.array([
    [1, 0],
    [0, -1]
], dtype=complex)


# Hadamard Gate
H = (1 / np.sqrt(2)) * np.array([
    [1, 1],
    [1, -1]
], dtype=complex)


# Phase Gate
S = np.array([
    [1, 0],
    [0, 1j]
], dtype=complex)


# T Gate
T = np.array([
    [1, 0],
    [0, np.exp(1j * np.pi / 4)]
], dtype=complex)


# Rotation about the X-axis
def RX(theta):

    return np.array([
        [np.cos(theta / 2), -1j * np.sin(theta / 2)],
        [-1j * np.sin(theta / 2), np.cos(theta / 2)]
    ], dtype=complex)


# Rotation about the Y-axis
def RY(theta):

    return np.array([
        [np.cos(theta / 2), -np.sin(theta / 2)],
        [np.sin(theta / 2), np.cos(theta / 2)]
    ], dtype=complex)


# Rotation about the Z-axis
def RZ(theta):

    return np.array([
        [np.exp(-1j * theta / 2), 0],
        [0, np.exp(1j * theta / 2)]
    ], dtype=complex)


# Controlled-NOT Gate
CNOT = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
], dtype=complex)


# Controlled-Z Gate
CZ = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, -1]
], dtype=complex)


# SWAP Gate
SWAP = np.array([
    [1, 0, 0, 0],
    [0, 0, 1, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1]
], dtype=complex)


def is_unitary(gate):

    if gate.ndim != 2 or gate.shape[0] != gate.shape[1]:
        return False

    identity = np.eye(gate.shape[0])

    return np.allclose(gate.conj().T @ gate, identity)