# BAGCHAL-Q

### Traditional Strategy. Quantum Exploration. New Possibilities.

[![Qiskit](https://img.shields.io/badge/Qiskit-Quantum-6929C4?style=for-the-badge&logo=qiskit&logoColor=white)](https://qiskit.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Qiskit Fall Fest](https://img.shields.io/badge/Qiskit%20Fall%20Fest-PNC%202026-FF6F00?style=for-the-badge)](https://qiskit.org/)

> A beginner-friendly quantum experiment inspired by **Bagchal (बाघ चाल)** — Nepal’s traditional Tigers and Goats strategy game.

---

## Project Vision

**Bagchal-Q** explores how quantum computing concepts like **superposition** and **measurement** can be connected to traditional strategy games.

Instead of building a complex AI, this project focuses on a clear and educational foundation that can later scale into more advanced applications.

### Current Goal
Create a simple but meaningful quantum experiment that:
- Demonstrates core quantum concepts
- Connects them to a cultural game from Nepal
- Stays understandable for beginners
- Can grow into larger experiments in the future

---

##  Current Experiments

### 1. Four Possible Outcomes (Main Demo)
Two qubits are placed in superposition using Hadamard gates, creating four equally likely outcomes:

| Outcome | State | Label | Meaning |
|---------|-------|-------|---------|
| 00 | `00` | **A** | Path / Choice A |
| 01 | `01` | **B** | Path / Choice B |
| 10 | `10` | **C** | Path / Choice C |
| 11 | `11` | **D** | Path / Choice D |

Each outcome appears approximately **25%** of the time (4096 shots).

### 2. Quantum Entanglement (Optional)
Demonstrates the Bell State using Hadamard + CNOT gates, where the two qubits become correlated.

---

## Potential Uses & Scaling Path

This project is designed as a **starting foundation**. Here are practical directions it can grow into:

### 1. Educational Tool
- Teaching superposition and measurement using a familiar cultural game
- Helping beginners understand quantum randomness visually
- Useful for workshops, classrooms, and Qiskit Fall Fest sessions

### 2. Decision Exploration
- Mapping multiple possible game choices to quantum outcomes
- Exploring how quantum probability distributions can represent uncertainty in strategy games
- Comparing classical random choice vs quantum measurement results

### 3. Future Scaling Ideas
| Level | What can be added |
|-------|-------------------|
| **Beginner** | Current 2-qubit demo with clear visualization |
| **Intermediate** | Add more qubits to represent more possible moves |
| **Advanced** | Explore quantum-inspired move selection |
| **Research** | Compare classical probability vs quantum distributions for decision making |

### 4. Possible Real-World Connection
While this project does not currently play Bagchal, the same idea of representing multiple possibilities can later be applied to:
- Strategy game AI experiments
- Uncertainty modeling
- Quantum-inspired decision systems
- Educational simulations

---



##### This is intentional. The project prioritizes clarity and understanding over complexity.

---

## 🛠️ Tech Stack

- **Qiskit** → Quantum circuit design
- **Qiskit Aer** → Simulation
- **Matplotlib** → Visualization
- **Python** → Core logic

---

## ▶️ How to Run

```bash
pip install qiskit qiskit-aer matplotlib
python bagchal_qc.py











   
