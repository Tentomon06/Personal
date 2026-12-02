import numpy as np
import pytest

from circuit import QuantumCircuit


def test_initialization():

    qc = QuantumCircuit(3)

    assert len(qc.state) == 8
    assert qc.state[0] == 1


def test_single_qubit_gate():

    qc = QuantumCircuit(2)

    qc.x(0)

    assert np.allclose(qc.state, [0, 0, 1, 0])


def test_second_qubit_gate():

    qc = QuantumCircuit(2)

    qc.x(1)

    assert np.allclose(qc.state, [0, 1, 0, 0])


def test_cnot():

    qc = QuantumCircuit(2)

    qc.x(0)
    qc.cnot(0, 1)

    assert np.allclose(qc.state, [0, 0, 0, 1])


def test_reverse_cnot():

    qc = QuantumCircuit(2)

    qc.x(1)
    qc.cnot(1, 0)

    assert np.allclose(qc.state, [0, 0, 0, 1])


def test_swap():

    qc = QuantumCircuit(2)

    qc.x(0)
    qc.swap(0, 1)

    assert np.allclose(qc.state, [0, 1, 0, 0])


def test_reset():

    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cnot(0, 1)
    qc.reset()

    assert np.allclose(qc.state, [1, 0, 0, 0])


def test_invalid_qubit():

    qc = QuantumCircuit(2)

    with pytest.raises(ValueError):
        qc.x(3)