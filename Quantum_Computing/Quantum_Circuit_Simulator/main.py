from circuit import QuantumCircuit

from Visualization.measurement_histogram import plot_histogram
from Visualization.statevector_plot import plot_statevector
from Visualization.circuit_diagram import plot_circuit


def main():

    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cnot(0, 1)

    qc.display()

    qc.display_history()

    results = qc.sample(1000)

    print("\nMeasurement Results:")
    print(results)

    plot_circuit(qc)

    plot_statevector(qc.state)

    plot_histogram(results)


if __name__ == "__main__":

    main()