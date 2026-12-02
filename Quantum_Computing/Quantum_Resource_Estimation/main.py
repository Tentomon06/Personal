import sys

from pathlib import Path

simulator_path = (
    Path(__file__).resolve().parent.parent
    / "Quantum_Circuit_Simulator"
)

sys.path.insert(0, str(simulator_path))

from circuit import QuantumCircuit

from resource_report import (
    generate_report,
    print_report
)


def main():

    qc = QuantumCircuit(4)

    # Example quantum circuit

    qc.h(0)
    qc.h(1)

    qc.cnot(0, 2)
    qc.cnot(1, 3)

    qc.t(0)
    qc.t(1)
    qc.t(2)

    qc.cnot(2, 3)

    qc.h(3)

    report = generate_report(qc)

    print_report(report)


if __name__ == "__main__":

    main()