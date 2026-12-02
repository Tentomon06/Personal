import numpy as np
import matplotlib.pyplot as plt


def plot_bloch_sphere(state):

    state = np.asarray(state, dtype=complex)

    if state.shape != (2,):
        raise ValueError("Expected a single-qubit state")

    norm = np.linalg.norm(state)

    if norm == 0:
        raise ValueError("Invalid state")

    state = state / norm

    alpha, beta = state

    # Bloch vector coordinates

    x = 2 * np.real(np.conj(alpha) * beta)
    y = 2 * np.imag(np.conj(alpha) * beta)
    z = abs(alpha)**2 - abs(beta)**2

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, np.pi, 100)

    X = np.outer(np.cos(u), np.sin(v))
    Y = np.outer(np.sin(u), np.sin(v))
    Z = np.outer(np.ones(len(u)), np.cos(v))

    ax.plot_surface(
        X, Y, Z,
        color="lightblue",
        alpha=0.15
    )

    ax.quiver(
        0, 0, 0,
        x, y, z,
        color="red",
        linewidth=3
    )

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_zlim(-1, 1)

    ax.set_box_aspect([1, 1, 1])

    ax.set_title("Bloch Sphere")

    plt.show()


if __name__ == "__main__":

    state = np.array([1, 1]) / np.sqrt(2)

    plot_bloch_sphere(state)