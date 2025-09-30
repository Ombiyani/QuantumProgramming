from qiskit import *
from qiskit_aer import QasmSimulator
from numpy import random

def create_constant_oracle(n):
    qr = QuantumRegister(n+1,"q")
    cr = ClassicalRegister(n,"c")

    constant_oracle = QuantumCircuit(qr, cr) 
    constant_oracle.x(n)
    
    return constant_oracle

def create_balanced_oracle(n):
    qr = QuantumRegister(n+1,"q")
    cr = ClassicalRegister(n,"c")

    balanced_oracle = QuantumCircuit(qr, cr) 
    balanced_oracle.cx(0, n)
    return balanced_oracle

def generate_random_oracle(n):
    if random.randint(2) == 1:
        return create_balanced_oracle(n) 
    else:
        return create_constant_oracle(n)

def construct_dj_circuit(n, oracle):
    qr = QuantumRegister(n+1,"q")
    cr = ClassicalRegister(n,"c")
    dj_circuit = QuantumCircuit(qr, cr)
    
    dj_circuit.x(n)
    
    for i in range(n+1):
        dj_circuit.h(i)
    dj_circuit.barrier()
    
    dj_circuit.compose(oracle, inplace=True)   
    dj_circuit.barrier()
    
    for i in range(n):
        dj_circuit.h(i)
    dj_circuit.barrier()
    
    dj_circuit.measure(range(n), range(n))
        
    return dj_circuit

def run_dj_circuit(qc):
    backend = QasmSimulator()

    result = backend.run(qc.reverse_bits(), shots = 10000).result()
    counts = result.get_counts()
    
    return counts


def main():
    n = int(input("Choose n: ")) # choose circuit size
    oracle = generate_random_oracle(n) # randomly generate oracle
    qc = construct_dj_circuit(n, oracle) # create Deutsch-Jozsa circuit
    counts = run_dj_circuit(qc) # run the circuit
    print(qc) # print the circuit
    print(counts) # print counts
    if '0' * n in counts: # if output is ever 0^n
        print("CONSTANT ORACLE")
    else: # if output is never 0^n
        print("BALANCED ORACLE")
if __name__ == "__main__":
    main()