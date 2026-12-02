import matplotlib.pyplot as plt


def plot_circuit(circuit):

    n = circuit.num_qubits

    operations = circuit.history

    fig, ax = plt.subplots(
        figsize=(max(6, len(operations) * 1.2), n + 2)
    )

    # Draw qubit wires

    for qubit in range(n):

        ax.hlines(
            qubit,
            0,
            len(operations) + 1,
            color="black"
        )

        ax.text(
            -0.2,
            qubit,
            f"q{qubit}",
            ha="right",
            va="center"
        )

    # Draw quantum gates

    for column, operation in enumerate(operations, 1):

        name = operation[0]

        if len(operation) == 2:

            target = operation[1]

            ax.text(
                column,
                target,
                name,
                ha="center",
                va="center",
                bbox=dict(
                    facecolor="lightblue",
                    edgecolor="black",
                    boxstyle="square"
                )
            )

        elif len(operation) == 3:

            control = operation[1]
            target = operation[2]

            ax.plot(
                [column, column],
                [control, target],
                color="black"
            )

            ax.scatter(
                column,
                control,
                color="black",
                zorder=3
            )

            symbol = {
                "CNOT": "X",
                "CZ": "Z"
            }.get(name, "U")

            ax.text(
                column,
                target,
                symbol,
                ha="center",
                va="center",
                bbox=dict(
                    facecolor="white",
                    edgecolor="black",
                    boxstyle="circle"
                )
            )

    ax.set_ylim(n - 0.5, -0.5)

    ax.set_xlim(-0.5, len(operations) + 1.5)

    ax.axis("off")

    ax.set_title("Quantum Circuit")

    plt.tight_layout()
    plt.show()