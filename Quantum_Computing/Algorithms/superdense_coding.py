from simulator_import import QuantumCircuit


def superdense_coding(message):

    if message not in ["00", "01", "10", "11"]:

        raise ValueError("Expected two classical bits")

    qc = QuantumCircuit(2)

    # Create shared Bell pair

    qc.h(0)
    qc.cnot(0, 1)

    # Alice encodes two classical bits

    if message[0] == "1":

        qc.z(0)

    if message[1] == "1":

        qc.x(0)

    # Bob decodes the message

    qc.cnot(0, 1)
    qc.h(0)

    return qc.measure()


if __name__ == "__main__":

    for message in ["00", "01", "10", "11"]:

        print(
            "Sent:", message,
            "Received:", superdense_coding(message)
        )