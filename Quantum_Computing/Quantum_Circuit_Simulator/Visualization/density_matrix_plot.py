import numpy as np
import matplotlib.pyplot as plt


def plot_density_matrix(rho):

    rho = np.asarray(rho, dtype=complex)

    if rho.ndim != 2 or rho.shape[0] != rho.shape[1]:
        raise ValueError("Expected a square matrix")

    dimension = rho.shape[0]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    real_plot = axes[0].imshow(
        rho.real,
        cmap="RdBu",
        vmin=-1,
        vmax=1
    )

    axes[0].set_title("Real Component")

    fig.colorbar(real_plot, ax=axes[0])

    imaginary_plot = axes[1].imshow(
        rho.imag,
        cmap="RdBu",
        vmin=-1,
        vmax=1
    )

    axes[1].set_title("Imaginary Component")

    fig.colorbar(imaginary_plot, ax=axes[1])

    for ax in axes:

        ax.set_xticks(range(dimension))
        ax.set_yticks(range(dimension))

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":

    state = np.array([1, 1]) / np.sqrt(2)

    rho = np.outer(state, state.conj())

    plot_density_matrix(rho)