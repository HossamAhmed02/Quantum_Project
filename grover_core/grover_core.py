import numpy as np
from math import floor, pi

def grover_iteration(circuit, qubits, ancillas, oracle, diffusion):


    n = len(qubits)
    N = 2 ** n

    R = floor((pi / 4) * np.sqrt(N))

    print(f"Running Grover for R = {R} iterations")

    for i in range(R):
        oracle(circuit, qubits, ancillas)
        diffusion(circuit, qubits, ancillas)

    return circuit
