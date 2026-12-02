def logical_error_rate(
    distance,
    physical_error,
    threshold=0.01,
    coefficient=0.1
):

    if distance < 1 or distance % 2 == 0:

        raise ValueError("Expected a positive odd distance")

    if not 0 < physical_error < threshold < 1:

        raise ValueError(
            "Physical error must be below threshold"
        )

    return coefficient * (
        physical_error / threshold
    )**((distance + 1) / 2)


def required_code_distance(
    physical_error,
    target_error,
    threshold=0.01
):

    if not 0 < target_error < 1:

        raise ValueError("Invalid target error")

    distance = 3

    while distance <= 999:

        error = logical_error_rate(
            distance,
            physical_error,
            threshold
        )

        if error <= target_error:

            return distance

        distance += 2

    raise ValueError("Distance exceeds model limit")


def physical_qubit_count(
    logical_qubits,
    distance
):

    # Approximate rotated surface-code patch

    return logical_qubits * (
        2 * distance**2 - 1
    )