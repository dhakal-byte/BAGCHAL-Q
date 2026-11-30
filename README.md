#  BAGCHAL-Q

### Traditional Strategy. Quantum Exploration. New Possibilities.

[![Qiskit](https://img.shields.io/badge/Qiskit-Quantum-6929C4?style=for-the-badge&logo=qiskit&logoColor=white)](https://qiskit.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Hackathon](https://img.shields.io/badge/Qiskit%20Fall%20Fest-PNC%202026-FF6F00?style=for-the-badge)](https://qiskit.org/)

> A beginner-friendly quantum experiment inspired by **Bagchal** (बाघ चाल) — Nepal’s traditional Tigers & Goats strategy game.

---

##  Project Idea

Bagchal is a classic Nepali board game where **4 Tigers** hunt **20 Goats**.

**Bagchal-Q** takes the spirit of *multiple possible outcomes* from this traditional strategy game and explores it using basic quantum computing.

We only use simple concepts that every beginner can understand:
- Hadamard gate (`H`)
- CNOT gate (`CX`)
- Measurement
- Qiskit Aer Simulator

---

##  Experiment 1: Four Possible Outcomes (Main Demo)

We put **two qubits** into superposition using Hadamard gates.

This creates **four equally likely outcomes**:

| Outcome | Binary | Label | Meaning              |
|---------|--------|-------|----------------------|
| 00      | `00`   | **A** | Path / Choice A      |
| 01      | `01`   | **B** | Path / Choice B      |
| 10      | `10`   | **C** | Path / Choice C      |
| 11      | `11`   | **D** | Path / Choice D      |

**Expected result:** Each outcome appears ≈ **25%** of the time.

We run the circuit **4096 times** and show a clear histogram.

# 1. Install packages
pip install qiskit qiskit-aer matplotlib

# 2. Run the project
python bagchal_qc.py
 You will see:
The quantum circuit
Measurement counts
A beautiful histogram of the four outcomes












     └───┘ ░  ║ └╥┘
c: 2/═════════╩══╩═
              0  1 
