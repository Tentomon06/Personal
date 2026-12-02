from gate_counter import (
    count_gates,
    total_gate_count,
    single_qubit_gate_count,
    two_qubit_gate_count
)

from circuit_depth import circuit_depth

from qubit_counter import (
    allocated_qubits,
    active_qubits,
    statevector_memory,
    full_operator_memory
)

from t_count import t_count, t_depth

from physical_qubits import (
    required_code_distance,
    physical_qubit_count
)

from runtime_estimator import estimate_runtime

from error_estimator import (
    estimate_success_probability
)


def generate_report(circuit):

    logical = allocated_qubits(circuit)

    distance = required_code_distance(
        physical_error=0.001,
        target_error=1e-10
    )

    physical = physical_qubit_count(
        logical,
        distance
    )

    return {
        "Logical Qubits": logical,

        "Active Qubits": active_qubits(circuit),

        "Total Gates": total_gate_count(circuit),

        "Single-Qubit Gates":
            single_qubit_gate_count(circuit),

        "Two-Qubit Gates":
            two_qubit_gate_count(circuit),

        "Gate Distribution": count_gates(circuit),

        "Circuit Depth": circuit_depth(circuit),

        "T Count": t_count(circuit),

        "T Depth": t_depth(circuit),

        "Statevector Memory (bytes)":
            statevector_memory(circuit),

        "Full Operator Memory (bytes)":
            full_operator_memory(circuit),

        "Estimated Code Distance": distance,

        "Estimated Physical Qubits": physical,

        "Estimated Runtime (ns)":
            estimate_runtime(circuit),

        "No-Error Probability":
            estimate_success_probability(circuit)
    }


def print_report(report):

    print("\nQUANTUM RESOURCE REPORT")

    print("=" * 55)

    for key, value in report.items():

        if isinstance(value, float):

            value = f"{value:.6f}"

        print(f"{key}: {value}")

    print("=" * 55)