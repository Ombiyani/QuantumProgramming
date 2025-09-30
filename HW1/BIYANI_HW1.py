from qiskit import *

qr = QuantumRegister(2,"q")
#intializing 2 qubits 
cr = ClassicalRegister(2,"c")
#intializing 2 classical bits

qc = QuantumCircuit(qr, cr)
#making combined circuit
print(qc)
#printing circuit


from qiskit.quantum_info import Statevector
#adds state vector class
state = Statevector(qc)
#copies state data of qc
print(state.data)

qc.x(0)
#adding an x gate on first qubit
state = Statevector(qc)

print(qc)
#showing addition of gate

state = Statevector(qc.reverse_bits())
#reverse state readout because quiskit does |... Q_1 Q_0>
print(state.data)

qc.h(1)
#adds hadamard to second qubit

state = Statevector(qc.reverse_bits())
print(state.data)

qc.measure(0,0)
#preforms single basis measurment of Q_0, and record on classical C_0
qc.measure(1,1)
#preforms single basis measurment of Q_1, and record on classical C_1

from qiskit_aer import QasmSimulator

backend = QasmSimulator()

result = backend.run(qc.reverse_bits(), shots = 100).result()
counts = result.get_counts()


print(counts)




qr1 = QuantumRegister(4,"q")
#intializing 4 qubits 
cr1 = ClassicalRegister(4,"c")
#intializing 4 classical bits

qc1 = QuantumCircuit(qr1, cr1)

for i in range(4):
    qc1.h(i)
    #apply hadamard to all 4 qubit
    qc1.measure(i,i)   
    #measure each qubit
    
job = backend.run(qc1.reverse_bits(), shots=10000).result()
counts = job.get_counts()
print(counts)


from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


hist_fig = plot_histogram(counts)  

# Save the histogram before showing
hist_fig.savefig('4QubitsRandomNumberGenerator.png')  

# Show the plot
plt.show()