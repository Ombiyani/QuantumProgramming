from qiskit import *
from qiskit_aer import QasmSimulator
from qiskit.circuit.library import grover_operator, MCMTGate, ZGate

from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def create_oracle(marked_state):
    n = len(marked_state)
    oracle = QuantumCircuit(n, n)
    for i in range(0, n):
        if int(marked_state[i])==0:
            oracle.x(i)
        
    oracle.append( MCMTGate(ZGate(), n-1, 1), list(range(n)))
        
    for i in range(0, n):    
        if int(marked_state[i])==0:
            oracle.x(i)
        
    return oracle

def create_grover_operator(oracle):
    grover_op = grover_operator(oracle)
    return grover_op


def create_grover_circuit(r, grover_op):
    grover_circuit = QuantumCircuit(grover_op.num_qubits, grover_op.num_qubits)
    
    for i in range(0, grover_op.num_qubits):
        grover_circuit.h(i)
    grover_circuit.compose(grover_op.power(r), inplace=True)
        
    grover_circuit.measure(range(grover_op.num_qubits), range(grover_op.num_qubits))
    return grover_circuit

def run_grover_circuit(marked_state, r):
    oracle = create_oracle(marked_state)
    grover_op = create_grover_operator(oracle)
    grover_circuit = create_grover_circuit(r, grover_op)
    print(grover_circuit)
    backend = QasmSimulator()
    grover_circuit = transpile(grover_circuit, backend)
    result = backend.run(grover_circuit.reverse_bits(), shots=10000).result()
    counts = result.get_counts()
    return counts   


def main():
    marked_state = "0010"
    r = 4
    
    counts = run_grover_circuit(marked_state,r)
    
    
    hist_fig = plot_histogram(counts, title="String 0010, r = 4")  

    # Save the histogram before showing
    hist_fig.savefig('HW4/R=4(non-optimal rotations).png')  

    #Show the plot
    plt.show()
    
    marked_state = "0010"
    r = 3
    
    counts = run_grover_circuit(marked_state,r)
    
    
    hist_fig1 = plot_histogram(counts, title="String 0010, r = 3")  

    # Save the histogram before showing
    hist_fig1.savefig('HW4/R=3(optimal rotations).png')  

    #Show the plot
    plt.show()

if __name__ == "__main__":
    main()