import sys
from pathlib import Path

simulator_path = (
    Path(__file__).resolve().parent.parent
    / "Quantum_Circuit_Simulator"
)

sys.path.insert(0, str(simulator_path))

from circuit import QuantumCircuit
from gates import *