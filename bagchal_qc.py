
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
##Initialize a 2-qubit quantum circuit (representing parallel paths in Bagchal / बाघचाल)

qc = QuantumCircuit(2)
# Apply Hadamard gates to put both qubits into equal superposition
# This models the strategic choices of Bagh (बाघ / Tigers) and Bakhra (बाख्रा / Goats) simultaneously
qc.h(0)
qc.h(1)
# Measure all qubits to collapse the quantum states into classical outcomes ('00', '01', '10', '11')
qc.measure_all()

print(qc.draw())
# Set up the Qiskit Aer simulator and run 4096 shots for statistical accuracy
simulator = AerSimulator()

job = simulator.run(
    transpile(qc, simulator),
    shots=4096
)

result = job.result()
counts = result.get_counts()

print("Bagchal-Q Results:", counts)
# Visualize the balanced probability distribution across all four possible outcomes
plot_histogram(
    counts,
    title="Bagchal-Q: Four Possible Outcomes"
)
