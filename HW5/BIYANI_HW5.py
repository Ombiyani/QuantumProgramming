from qiskit import *
from qiskit.circuit.library import UnitaryGate, QFT
from qiskit_aer import QasmSimulator
from math import gcd, floor, log
from fractions import Fraction
import numpy as np

def mod_multi_gate(a, N):
    if (gcd(a, N) != 1):
        raise ValueError("gcd(a,N) not equal to 1")
    else:
        n = floor(log(N-1, 2)) + 1
        U = np.zeros((2**n, 2**n), dtype=complex)
        for i in range(2**n):
            for j in range(2**n):
                if (j == a* i % N) and (i < N):
                    U[i][j] = 1
                elif (i == j and i >= N):
                    U[i][j] = 1
        Ua = UnitaryGate(U, label="U_a")
        Ua.name = f"(U_{a})"
        return Ua
        
                    
def period_finding_circuit(a,N):
    if (gcd(a, N) != 1):
        raise ValueError("gcd(a,N) not equal to 1")
    else:
        #make the correct size circuit
        n = floor(log(N-1, 2))+1
        m = 2*n
        circuit = QuantumCircuit(m+n, m+n)
        
        #prep states m in hadmard
        for i in range(m):
            circuit.h(i)
            
        #encode binary a in n
        inta = bin(a)[1:] 
        for i in range(len(inta)):
            if(inta[i] == "1"):
                #circuit.x(m+n-1-i)
                circuit.x(m+i)
                
        # Apply controlled-U_a gates
        circuit.barrier()
        
        
        target = circuit.qubits[m:n+m]
        
        for i in range(m):
            
            circuit.compose((mod_multi_gate(a, N).power(2**i)).control(1), qubits=  [m-i-1] + list(target), inplace=True)
        
        #apply qft 
        circuit.barrier()
        circuit.append(QFT(m), range(m))
        
        # Measure the qubits
        circuit.barrier()
        circuit.measure(range(m+n), range(m+n))
        return circuit
    
def run_QPF(a,N):
    if (gcd(a, N) != 1):
        raise ValueError("gcd(a,N) not equal to 1")
    else:
        backend = QasmSimulator()
        qc = period_finding_circuit(a,N)
        
        transpiled_circuit = transpile(qc, backend)
        result = backend.run(transpiled_circuit.reverse_bits(), shots=1).result()
        
        counts = result.get_counts()
        return counts 
    
def closest_fraction(y,K,N):
    return Fraction(y/K).limit_denominator(N).denominator

def find_order(a,N):
    if (gcd(a, N) != 1):
        raise ValueError("gcd(a,N) not equal to 1")
    else:
        
        runs = 0
        m = 2*(floor(log(N-1, 2))+1)
        while (True):
            runs += 1
            output = run_QPF(a,N)
            measured_value = max(output, key=output.get)  
            measured_value = measured_value[:m]
            measured_int = int(measured_value, 2) 
            r = closest_fraction(measured_int , 2**m, N)
            if (a**r % N == 1 ):
                return [r, runs]

            
def main():
    a = 7
    N = 15
    r = find_order(a,N)
    print(r[0])
    print(r[1])
    
if __name__ == "__main__":
    main()