"""Quantum Random Number Generator using the Qiskit Aer simulator."""
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def generate_random_bits(num_bits: int) -> str:
    """Generate num_bits simulated quantum measurement bits."""
    if not isinstance(num_bits, int) or not 1 <= num_bits <= 256:
        raise ValueError("num_bits must be an integer from 1 to 256.")
    circuit = QuantumCircuit(num_bits, num_bits)
    for qubit in range(num_bits):
        circuit.h(qubit)
    circuit.measure(range(num_bits), range(num_bits))
    simulator = AerSimulator(method="stabilizer")
    result = simulator.run(circuit, shots=1).result()
    return next(iter(result.get_counts())).replace(" ", "")

def generate_classical_bits(num_bits: int) -> str:
    """Generate comparison bits using Python's secrets module."""
    import secrets
    if not isinstance(num_bits, int) or not 1 <= num_bits <= 256:
        raise ValueError("num_bits must be an integer from 1 to 256.")
    return "".join(secrets.choice("01") for _ in range(num_bits))
