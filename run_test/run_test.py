from qiskit import QuantumCircuit
from grover_core import grover_iteration

def fake_oracle(circuit, qubits, ancillas):
    #oracle test
    circuit.z(qubits[0])

def fake_diffusion(circuit, qubits, ancillas):
    #diffusion test
    circuit.h(qubits)
    circuit.z(qubits)
    circuit.h(qubits)

qc = QuantumCircuit(3)

grover_iteration(
    qc,
    qubits=[0,1,2],
    ancillas=[],
    oracle=fake_oracle,
    diffusion=fake_diffusion
)

print(qc)
