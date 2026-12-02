import numpy as np

from amplitude_damping import amplitude_damping
from phase_damping import phase_damping


def relaxation_probability(t, T1):

    if t < 0 or T1 <= 0:

        raise ValueError("Invalid time parameters")

    return 1 - np.exp(-t / T1)


def dephasing_probability(t, T_phi):

    if t < 0 or T_phi <= 0:

        raise ValueError("Invalid time parameters")

    return 1 - np.exp(-2 * t / T_phi)


def evolve_state(rho, t, T1, T_phi):

    gamma_1 = relaxation_probability(t, T1)

    gamma_phi = dephasing_probability(t, T_phi)

    rho = amplitude_damping(rho, gamma_1)

    rho = phase_damping(rho, gamma_phi)

    return rho


def coherence_time(T1, T_phi):

    return 1 / (
        1 / (2 * T1)
        + 1 / T_phi
    )