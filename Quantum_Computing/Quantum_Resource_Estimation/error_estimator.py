def estimate_success_probability(
    circuit,
    single_qubit_error=0.001,
    two_qubit_error=0.01
):

    if not 0 <= single_qubit_error <= 1:

        raise ValueError("Invalid error probability")

    if not 0 <= two_qubit_error <= 1:

        raise ValueError("Invalid error probability")

    probability = 1.0

    for operation in circuit.history:

        if operation[0] == "I":

            continue

        if len(operation) == 2:

            probability *= (
                1 - single_qubit_error
            )

        elif len(operation) == 3:

            probability *= (
                1 - two_qubit_error
            )

    return probability


def estimate_failure_probability(
    circuit,
    single_qubit_error=0.001,
    two_qubit_error=0.01
):

    return 1 - estimate_success_probability(
        circuit,
        single_qubit_error,
        two_qubit_error
    )


def logical_failure_probability(
    logical_error,
    operations
):

    return 1 - (
        1 - logical_error
    )**operations