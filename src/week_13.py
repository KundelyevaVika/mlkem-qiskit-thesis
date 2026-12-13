from funcs import *
import math
from qiskit import QuantumCircuit
from qiskit.circuit.library import grover_operator
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime import Sampler
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime.fake_provider import FakeBrisbane
from qiskit_ibm_runtime import QiskitRuntimeService

q, B = 7, 1
a1, t1 = [3], [2]
a2, t2 = [5], [3]
a3, t3 = [4, 5], [1, 2]
a4, t4 = [1, 3], [6, 3]

a_list = [a1, a2, a3, a4]
t_list = [t1, t2, t3, t4]

backend = AerSimulator()
pmaer = generate_preset_pass_manager(backend=backend, optimization_level=1)
sampler = Sampler(mode=backend)

noisy_backend = FakeBrisbane()
pmnoisy = generate_preset_pass_manager(backend=noisy_backend, optimization_level=1, seed_transpiler=1)
noisy_sampler = Sampler(mode=noisy_backend)

service = QiskitRuntimeService()
real_backend = service.least_busy(operational=True, simulator=False, min_num_qubits=127)
pmreal = generate_preset_pass_manager(backend=real_backend, optimization_level=3)
real_sampler = Sampler(mode=real_backend)

print("Ideal simulation:\n\n")

for a, t in zip(a_list, t_list):
    oracle = constraint_oracle(a, t, q, B)
    _, marked_states = find_marked_states(a, t, q, B)
    opt = optimal_num_iterations(marked_states)

    circuit = build_final_circuit(oracle, marked_states, opt)

    isa_qc = pmaer.run(circuit)
    job = sampler.run([isa_qc], shots=1024)
    counts = job.result()[0].data.meas.get_counts()
    shots = sum(counts.values())
    p_valid = sum(counts.get(b, 0) for b in marked_states) / shots

    n = len(a)

    isa_qc = pmnoisy.run(circuit)

    print(f"Report:\na - {a}, t - {t}\nSuccess probability: {p_valid:.1%}\nNumber of qubits: {oracle.num_qubits}\nGrover iteration count: {opt}\nOriginal circuit depth: {circuit.depth()}\nTranspiled depth: {isa_qc.depth()}\nTotal gate count: {sum(isa_qc.count_ops().values())}\nTwo-qubit gate count: {isa_qc.num_nonlocal_gates()}\n\n")

print("Noisy simulation using FakeBrisbane:\n\n")

for a, t in zip(a_list, t_list):
    oracle = constraint_oracle(a, t, q, B)
    _, marked_states = find_marked_states(a, t, q, B)
    opt = optimal_num_iterations(marked_states)

    circuit = build_final_circuit(oracle, marked_states, opt)

    isa_qc = pmnoisy.run(circuit)
    job = noisy_sampler.run([isa_qc], shots=1024)
    counts = job.result()[0].data.meas.get_counts()
    shots = sum(counts.values())
    p_valid = sum(counts.get(b, 0) for b in marked_states) / shots

    n = len(a)

    print(f"Report:\na - {a}, t - {t}\nSuccess probability: {p_valid:.1%}\nNumber of qubits: {oracle.num_qubits}\nGrover iteration count: {opt}\nOriginal circuit depth: {circuit.depth()}\nTranspiled depth: {isa_qc.depth()}\nTotal gate count: {sum(isa_qc.count_ops().values())}\nTwo-qubit gate count: {isa_qc.num_nonlocal_gates()}\n\n")

print("Run on real IBM quantum computer:", real_backend.name, "\n\n")

# 1. build all circuits and remember what belongs to each of them
circuits = []
reports = []
for a, t in zip(a_list, t_list):
    oracle = constraint_oracle(a, t, q, B)
    _, marked_states = find_marked_states(a, t, q, B)
    opt = optimal_num_iterations(marked_states)

    circuit = build_final_circuit(oracle, marked_states, opt)
    isa_qc = pmreal.run(circuit)

    circuits.append(isa_qc)
    reports.append({"a": a, "t": t, "marked_states": marked_states,
                    "num_qubits": oracle.num_qubits, "opt": opt,
                    "circuit": circuit, "isa_qc": isa_qc})

# 2. send all circuits in one job
job = real_sampler.run(circuits, shots=1024)
print("Job ID:", job.job_id())   # save job id

# 3. wait for the result and go through it circuit by circuit\
# job.result() is what’s freezing
result = job.result()
for i, r in enumerate(reports): 
    counts = result[i].data.meas.get_counts()   # result of the i-th circuit
    shots = sum(counts.values())
    p_valid = sum(counts.get(b, 0) for b in r["marked_states"]) / shots

    print(f"Report:\na - {r['a']}, t - {r['t']}\nSuccess probability: {p_valid:.1%}\nNumber of qubits: {r['num_qubits']}\nGrover iteration count: {r['opt']}\nOriginal circuit depth: {r['circuit'].depth()}\nTranspiled depth: {r['isa_qc'].depth()}\nTotal gate count: {sum(r['isa_qc'].count_ops().values())}\nTwo-qubit gate count: {r['isa_qc'].num_nonlocal_gates()}\n\n")