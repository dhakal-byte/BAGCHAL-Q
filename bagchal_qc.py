
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

qc = QuantumCircuit(2)

qc.h(0)
qc.h(1)

qc.measure_all()

print(qc.draw())

simulator = AerSimulator()

job = simulator.run(
    transpile(qc, simulator),
    shots=4096
)

result = job.result()
counts = result.get_counts()

print("Bagchal-Q Results:", counts)

plot_histogram(
    counts,
    title="Bagchal-Q: Four Possible Outcomes"
)
