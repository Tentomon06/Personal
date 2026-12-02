from error_injection import apply_pauli
from syndrome_detection import detect_syndrome


def anticommutes(pauli_1, pauli_2):

    count = 0

    for a, b in zip(pauli_1, pauli_2):

        if a != "I" and b != "I" and a != b:

            count += 1

    return count % 2


def error_syndrome(error, stabilizers):

    return tuple(
        anticommutes(error, stabilizer)
        for stabilizer in stabilizers
    )


def build_decoder(stabilizers, error_types):

    n = len(stabilizers[0])

    lookup = {
        tuple([0] * len(stabilizers)): "I" * n
    }

    for qubit in range(n):

        for error_type in error_types:

            error = ["I"] * n

            error[qubit] = error_type

            error = "".join(error)

            syndrome = error_syndrome(
                error,
                stabilizers
            )

            lookup.setdefault(syndrome, error)

    return lookup


def correct_error(state, stabilizers, error_types):

    state, syndrome = detect_syndrome(
        state,
        stabilizers
    )

    lookup = build_decoder(
        stabilizers,
        error_types
    )

    if syndrome not in lookup:

        raise ValueError("Unrecognized syndrome")

    correction = lookup[syndrome]

    corrected = apply_pauli(state, correction)

    return corrected, syndrome, correction