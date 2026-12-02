import numpy as np
import pytest

from qubit import Qubit
from gates import X, H, Z


def test_initial_state():

    q = Qubit()

    assert np.allclose(q.state, [1, 0])


def test_normalization():

    q = Qubit(3, 4)

    assert np.isclose(np.linalg.norm(q.state), 1)


def test_invalid_state():

    with pytest.raises(ValueError):
        Qubit(0, 0)


def test_probabilities():

    q = Qubit(1, 1)

    assert np.allclose(q.probabilities(), [0.5, 0.5])


def test_pauli_x():

    q = Qubit()

    q.apply_gate(X)

    assert np.allclose(q.state, [0, 1])


def test_hadamard():

    q = Qubit()

    q.apply_gate(H)

    assert np.allclose(
        q.state,
        np.array([1, 1]) / np.sqrt(2)
    )


def test_phase_flip():

    q = Qubit(1, 1)

    q.apply_gate(Z)

    assert np.allclose(
        q.state,
        np.array([1, -1]) / np.sqrt(2)
    )


def test_reset():

    q = Qubit(0, 1)

    q.reset()

    assert np.allclose(q.state, [1, 0])