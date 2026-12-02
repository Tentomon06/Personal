import numpy as np

from noise_channels import (
    apply_channel,
    validate_probability
)


def amplitude_damping(rho, gamma):

    validate_probability(gamma)

    E0 = np.array([
        [1, 0],
        [0, np.sqrt(1 - gamma)]
    ], dtype=complex)

    E1 = np.array([
        [0, np.sqrt(gamma)],
        [0, 0]
    ], dtype=complex)

    return apply_channel(rho, [E0, E1])