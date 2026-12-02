import numpy as np
import matplotlib.pyplot as plt


def plot_statevector(state):

    state = np.asarray(state, dtype=complex)

    if len(state) == 0:
        raise ValueError("Empty statevector")

    n = int(np.log2(len(state)))

    if 2**n != len(state):
        raise ValueError("Invalid statevector dimension")

    labels = [
        format(i, f"0{n}b")
        for i in range(len(state))
    ]

    positions = np.arange(len(state))

    plt.bar(
        positions - 0.2,
        state.real,
        width=0.4,
        label="Real"
    )

    plt.bar(
        positions + 0.2,
        state.imag,
        width=0.4,
        label="Imaginary"
    )

    plt.xticks(positions, labels)

    plt.xlabel("Basis State")
    plt.ylabel("Amplitude")
    plt.title("Quantum Statevector")

    plt.axhline(0, color="black", linewidth=0.5)

    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":

    state = np.array([1, 0, 0, 1]) / np.sqrt(2)

    plot_statevector(state)