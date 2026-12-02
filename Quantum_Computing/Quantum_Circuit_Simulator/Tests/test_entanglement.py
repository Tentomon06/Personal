import numpy as np

from circuit import QuantumCircuit


def test_bell_state():

    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cnot(0, 1)

    expected = np.array(
        [1, 0, 0, 1],
        dtype=complex
    ) / np.sqrt(2)

    assert np.allclose(qc.state, expected)


def test_bell_probabilities():

    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cnot(0, 1)

    assert np.allclose(
        qc.probabilities(),
        [0.5, 0, 0, 0.5]
    )


def test_ghz_state():

    qc = QuantumCircuit(3)

    qc.h(0)
    qc.cnot(0, 1)
    qc.cnot(0, 2)

    expected = np.zeros(8, dtype=complex)

    expected[0] = 1 / np.sqrt(2)
    expected[7] = 1 / np.sqrt(2)

    assert np.allclose(qc.state, expected)


def test_entanglement():

    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cnot(0, 1)

    matrix = qc.state.reshape(2, 2)

    singular_values = np.linalg.svd(
        matrix,
        compute_uv=False
    )

    # Schmidt rank greater than one
    # indicates entanglement.

    assert np.sum(singular_values > 1e-10) == 2