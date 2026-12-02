import numpy as np
import matplotlib.pyplot as plt

from density_matrix import pure_density_matrix, purity
from depolarizing import depolarizing_channel
from amplitude_damping import amplitude_damping
from phase_damping import phase_damping
from fidelity import state_density_fidelity
from decoherence import evolve_state


def main():

    state = np.array([1, 1]) / np.sqrt(2)

    rho = pure_density_matrix(state)

    probabilities = np.linspace(0, 1, 100)

    channels = {
        "Depolarizing": depolarizing_channel,
        "Amplitude Damping": amplitude_damping,
        "Phase Damping": phase_damping
    }

    for name, channel in channels.items():

        values = []

        for p in probabilities:

            noisy_state = channel(rho, p)

            values.append(
                state_density_fidelity(
                    state,
                    noisy_state
                )
            )

        plt.plot(
            probabilities,
            values,
            label=name
        )

    plt.xlabel("Noise Parameter")

    plt.ylabel("State Fidelity")

    plt.title("Quantum Noise Comparison")

    plt.legend()
    plt.grid()
    plt.show()

    # Time-dependent decoherence

    times = np.linspace(0, 100, 200)

    T1 = 50
    T_phi = 80

    purities = []

    for time in times:

        noisy_state = evolve_state(
            rho,
            time,
            T1,
            T_phi
        )

        purities.append(purity(noisy_state))

    plt.plot(times, purities)

    plt.xlabel("Time (arbitrary units)")

    plt.ylabel("Purity")

    plt.title("Time-Dependent Decoherence")

    plt.grid()
    plt.show()


if __name__ == "__main__":

    main()