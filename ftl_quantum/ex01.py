from qiskit.visualization import plot_histogram
from qiskit_aer.primitives import SamplerV2
from qiskit import QuantumCircuit
import matplotlib.pyplot as plt

circuit = QuantumCircuit(1)
circuit.h(0)
circuit.measure_all()
circuit.draw(output='mpl')
plt.savefig('assets/quantum_circuit.png')
result_ideal = SamplerV2().run([circuit], shots=500).result()
res = result_ideal[0].data.meas.get_counts()
for key in res:
    res[key] = res[key] / 500
print(res)
figure = plot_histogram(res)
plt.savefig('assets/superposition_result.png')