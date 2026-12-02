import numpy as np
import pytest

from gates import (
    I, X, Y, Z, H, S, T,
    RX, RY, RZ,
    CNOT, CZ, SWAP,
    is_unitary
)


@pytest.mark.parametrize(
    "gate",
    [I, X, Y, Z, H, S, T, CNOT, CZ, SWAP]
)
def test_unitarity(gate):

    assert is_unitary(gate)


@pytest.mark.parametrize("gate", [X, Y, Z, H])
def test_self_inverse(gate):

    assert np.allclose(gate @ gate, I)


def test_hadamard_identity():

    assert np.allclose(H @ Z @ H, X)


def test_phase_gate():

    assert np.allclose(S @ S, Z)


def test_t_gate():

    assert np.allclose(T @ T, S)


def test_rotation_gates():

    theta = np.pi / 3

    assert is_unitary(RX(theta))
    assert is_unitary(RY(theta))
    assert is_unitary(RZ(theta))


def test_cnot_inverse():

    assert np.allclose(CNOT @ CNOT, np.eye(4))


def test_swap_inverse():

    assert np.allclose(SWAP @ SWAP, np.eye(4))