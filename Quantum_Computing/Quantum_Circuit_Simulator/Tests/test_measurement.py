import numpy as np

from qubit import Qubit
from circuit import QuantumCircuit
from gates import H


def test_measure_zero():

    q = Qubit(1, 0)

    assert q.measure() == 0


def test_measure_one():

    q = Qubit(0, 1)

    assert q.measure() == 1


def test_measurement_collapse():

    q = Qubit()

    q.apply_gate(H)

    result = q.measure()

    expected = [1, 0] if result == 0 else [0, 1]

    assert np.allclose(q.state, expected)


def test_repeated_measurement():

    q = Qubit(1, 1)

    first = q.measure()
    second = q.measure()

    assert first == second


def test_circuit_sampling():

    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cnot(0, 1)

    results = qc.sample(1000)

    assert sum(results.values()) == 1000

    assert set(results).issubset({"00", "11"})


def test_sampling_preserves_state():

    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cnot(0, 1)

    initial = qc.state.copy()

    qc.sample(1000)

    assert np.allclose(initial, qc.state)