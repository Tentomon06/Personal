import numpy as np

from math import gcd
from fractions import Fraction

from quantum_phase_estimation import phase_estimation


def modular_unitary(a, N):

    dimension = 2**int(np.ceil(np.log2(N)))

    U = np.zeros(
        (dimension, dimension),
        dtype=complex
    )

    for x in range(dimension):

        if x < N:

            y = (a * x) % N

        else:

            y = x

        U[y, x] = 1

    return U


def quantum_order_finding(a, N):

    U = modular_unitary(a, N)

    dimension = len(U)

    initial_state = np.zeros(
        dimension,
        dtype=complex
    )

    initial_state[1] = 1

    precision = 2 * int(np.ceil(np.log2(N)))

    phase = phase_estimation(
        U,
        initial_state,
        precision
    )

    if phase == 0:

        return None

    fraction = Fraction(phase).limit_denominator(N)

    denominator = fraction.denominator

    # Verify candidate order and small multiples

    for r in range(denominator, N + 1, denominator):

        if pow(a, r, N) == 1:

            return r

    return None


def shor(N, attempts=20):

    if N <= 3:

        return None

    if N % 2 == 0:

        return 2, N // 2

    for _ in range(attempts):

        a = np.random.randint(2, N)

        common = gcd(a, N)

        if 1 < common < N:

            return common, N // common

        r = quantum_order_finding(a, N)

        if r is None or r % 2 != 0:

            continue

        x = pow(a, r // 2, N)

        if x in (1, N - 1):

            continue

        for factor in [
            gcd(x - 1, N),
            gcd(x + 1, N)
        ]:

            if 1 < factor < N:

                return factor, N // factor

    return None


if __name__ == "__main__":

    N = 15

    print("Integer:", N)

    print("Factors:", shor(N))