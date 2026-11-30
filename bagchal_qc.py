# BAGCHAL-QC: Four Possible Outcomes
# Run `pip install qiskit qiskit-aer matplotlib` in your terminal before running this file.

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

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
plt.show()
