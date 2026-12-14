# Quantum Random Number Generator with Interactive Dashboard

## Overview
This project demonstrates random-bit generation with a quantum circuit simulated by Qiskit Aer. Each qubit starts in |0>, receives a Hadamard gate, and is measured. A Streamlit dashboard displays the bits, decimal and hexadecimal representations, bit counts, percentages, a chart, and Shannon entropy.

**Important:** This version uses a simulator, not physical quantum hardware. Do not describe it as a hardware QRNG or use its output as production cryptographic keys.

## Features
- Generate 1–256 simulated measurement bits.
- Convert the binary sequence to decimal and hexadecimal.
- Show zero/one counts and percentages.
- Calculate binary Shannon entropy.
- Compare with a Python `secrets`-based classical sample.

## Windows setup
Open this folder in VS Code and run these commands in the terminal:

```powershell
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run
```powershell
streamlit run app.py
```
Open the local URL printed in the terminal.

## Files
- `quantum_rng.py`: creates and runs the Qiskit Aer circuit.
- `statistics_utils.py`: calculates bit statistics and entropy.
- `app.py`: Streamlit dashboard.
- `requirements.txt`: required packages.

## Circuit steps
1. Initialize n qubits in |0>.
2. Apply a Hadamard gate to each qubit.
3. Measure each qubit into a classical bit.
4. Run one shot on Aer and read the resulting bit string.

## Entropy
H = -p(0) log2(p(0)) - p(1) log2(p(1)).
An ideally balanced binary source has entropy 1 bit per bit.

## Limitation
Aer simulates the circuit. It does not establish that randomness came from a physical quantum device.
