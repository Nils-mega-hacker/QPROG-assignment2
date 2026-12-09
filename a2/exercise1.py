import numpy as np
from qiskit import QuantumCircuit

#To implement the QFT, you will need the following ingredients.
#• Hadamard gates. To add a Hadamard gate on the i-th qubit of the circuit circuit,
#call the method circuit.h(i).
#• Controlled Phase Gates. To add a controlled phase gate with phase shift theta, control
#qubit i and target qubit j, call the method circuit.cp(theta,i,j).
#• Swap gates. This gate swaps two qubits. To swap qubits i and j, call the method
#circuit.swap(i,j).
#• Barriers, to help visualize subblocks in the circuit. To apply a barrier, call the method
#circuit.barrier().
#• A sufficiently good approximation of the number π = 3.1415.... For instance, you can
#call import numpy as np and then use np.pi.



#1.2
def apply_qft(n, circuit):
    for j in range(n-1, -1, -1):
        circuit.barrier()
        circuit.h(j)
        for k in range(j-1, -1, -1):
            theta = np.pi / (2**(j-k))
            circuit.cp(theta,j,k)
    circuit.barrier()
    for i in range(n//2):
        circuit.swap(i, n-i-1)
            
    
#n=3  
#n=4
#circuit = QuantumCircuit (n ,0)
#apply_qft (n , circuit )
#print ( circuit )
#print ()



#1.3
def apply_iqft(n, circuit):
    for i in range(n//2 - 1, -1, -1):
        circuit.swap(i, n-i-1)
        
    circuit.barrier()
    
    for j in range(n):
        for k in range(j):
            theta = np.pi / (2**(j-k))
            circuit.cp(-theta,j,k)
        circuit.h(j)
        circuit.barrier()
    circuit.barrier()
    
#n = 4
#circuit = QuantumCircuit (n ,0)
#apply_iqft (n , circuit )
#print ( circuit )
#print ()



#1.4
def apply_qft_gen(qubits, circuit):
    for j in range(len(qubits)-1, -1, -1):
        circuit.barrier()
        circuit.h(qubits[j])
        for k in range(j-1, -1, -1):
            theta = np.pi / (2**(j-k))
            circuit.cp(theta,qubits[j],qubits[k])
    circuit.barrier()
    for i in range(len(qubits)//2):
        circuit.swap(qubits[i], qubits[len(qubits)-i-1])
        
def apply_iqft_gen(qubits, circuit):
    for i in range(len(qubits)//2 - 1, -1, -1):
        circuit.swap(qubits[i], qubits[len(qubits)-i-1])
        
    circuit.barrier()
    
    for j in range(len(qubits)):
        for k in range(j):
            theta = np.pi / (2**(j-k))
            circuit.cp(-theta,qubits[j],qubits[k])
        circuit.h(qubits[j])
        circuit.barrier()
    circuit.barrier()
    
# Test QFT generalized
qubits = [3, 1, 4]
circuit = QuantumCircuit(5, 0)

apply_qft_gen(qubits, circuit)

print("QFT:")
print(circuit)

# Test IQFT generalized
circuit = QuantumCircuit(5, 0)

apply_iqft_gen(qubits, circuit)

print("IQFT:")
print(circuit)