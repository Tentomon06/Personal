import numpy as np

import bit_flip_code
import phase_flip_code
import shor_code
import steane_code

from error_injection import inject_error


def test_code(name, code, n, error_types):

    alpha = np.sqrt(0.3)

    beta = 1j * np.sqrt(0.7)

    original = np.array(
        [alpha, beta],
        dtype=complex
    )

    encoded = code.encode(alpha, beta)

    passed = 0

    total = 0

    print(f"\n{name}")

    for qubit in range(n):

        for error_type in error_types:

            corrupted = inject_error(
                encoded,
                qubit,
                error_type
            )

            corrected, syndrome, correction = code.correct(
                corrupted
            )

            recovered = code.decode(corrected)

            fidelity = abs(
                np.vdot(original, recovered)
            )**2

            success = np.isclose(
                fidelity,
                1,
                atol=1e-8
            )

            passed += int(success)

            total += 1

            print(
                f"Error {error_type} on qubit {qubit}: "
                f"Syndrome={syndrome}, "
                f"Fidelity={fidelity:.6f}, "
                f"Passed={success}"
            )

    print(f"Successful corrections: {passed}/{total}")


def main():

    test_code(
        "Three-Qubit Bit-Flip Code",
        bit_flip_code,
        3,
        ["X"]
    )

    test_code(
        "Three-Qubit Phase-Flip Code",
        phase_flip_code,
        3,
        ["Z"]
    )

    test_code(
        "Nine-Qubit Shor Code",
        shor_code,
        9,
        ["X", "Y", "Z"]
    )

    test_code(
        "Seven-Qubit Steane Code",
        steane_code,
        7,
        ["X", "Y", "Z"]
    )


if __name__ == "__main__":

    main()