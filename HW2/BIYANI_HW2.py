from qiskit import *
from qiskit_aer import QasmSimulator

def state_preparation():
    qr = QuantumRegister(2,"q")
    #intializing 2 qubits 
    
    
    cr = ClassicalRegister(2,"c")
    #intializing 2 classical bits

    qc = QuantumCircuit(qr, cr) 
    qc.h(0)
    qc.cx(0,1)
    return qc 

def encode(qc, x):
    
    if (not isinstance(x, str)) or (x not in {"00", "01", "10", "11"}):
        print("Invalid input")
        return -1  # Return -1 as an error code
    
    
    if x == "00":
        pass
    elif x == "01":
        qc.x(0)
    elif x == "10":
        qc.z(0)
    elif x == "11":
        qc.y(0)
        
    return qc
    
   

def decode(qc):

    qc.cx(0,1)
    qc.h(0)
    return qc
    
def measure(qc):
    qc.measure(0,0)
    qc.measure(1,1)
    return qc

        
    
def run_protocol(qc):
    backend = QasmSimulator()

    result = backend.run(qc.reverse_bits(), shots = 10000).result()
    counts = result.get_counts()
    
    return counts

def main():
    qc = state_preparation() # Alice and Bob share |Phi+>
    qc.barrier() # insert barrier in circuit
    x = input("Message: ") # Alice chooses x in {00,01,10,11}
    qc = encode(qc,x) # Alice encodes x
    qc.barrier() # insert barrier in circuit
    
    # Alice sends her qubit to Bob
    qc = decode(qc) # Bob decodes
    qc.barrier() # insert barrier in circuit
    qc = measure(qc) # Bob measures
    
    print(run_protocol(qc)) # Verify that Bob recovers x
    print(qc) # print the overall circuit
if __name__ == "__main__":
    main()