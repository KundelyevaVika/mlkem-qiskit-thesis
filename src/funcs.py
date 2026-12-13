from itertools import product
import math
from qiskit import QuantumCircuit
from qiskit.circuit.library import grover_operator, MCMTGate, ZGate
from qiskit.circuit.library import grover_operator

def mod_q(x, q):
    """Return x reduced modulo q, in the range {0, ..., q-1}."""
    return x % q


def centered_mod(x, q):
    """Return x modulo q in centered form, in the range {-(q//2), ..., q//2}.

    Example (q = 7): 6 -> -1, 5 -> -2, 4 -> -3, 3 -> 3.
    Used to recognise "small" values such as errors: -1 is stored as 6 mod 7.
    """

    # % operator returns always positive remainder (e.g. -8 % 7 = 6)
    r = x % q
    if r > q // 2:
        r -= q
    return r


def centered_mod_poly(poly, q):
    """Apply centered reduction to every coefficient of a polynomial.

    Same logic as centered_mod, applied coefficient by coefficient.
    """
    a = []
    for x in poly:
        a.append(centered_mod(x, q))
    return a


def poly_add(a, b, q):
    """Add two polynomials of the same length coefficient-wise modulo q.

    Polynomials are lists of coefficients: [c0, c1, ...] means c0 + c1*x + ...
    Note: zip stops at the shorter list, so a and b must have equal length.
    """
    result = []

    # zip pairs coefficients of the same power: (a0, b0), (a1, b1), ...
    for x, y in zip(a, b):
        result.append(mod_q(x + y, q))

    return result


def poly_sub(a, b, q):
    """Subtract polynomial b from a coefficient-wise modulo q.

    Note: like poly_add, assumes a and b have equal length.
    """
    result = []

    for x, y in zip(a, b):
        result.append(mod_q(x - y, q))

    return result


def poly_add_generative(a, b, q):
    """Add two polynomials of possibly different lengths modulo q.

    The shorter polynomial is treated as if padded with zeros,
    e.g. [1, 2] + [3] -> [4, 2].
    """
    result = []

    # the result has as many coefficients as the longer polynomial
    length = max(len(a), len(b))

    for i in range(length):
        # missing coefficients are treated as 0
        ai = a[i] if i < len(a) else 0
        bi = b[i] if i < len(b) else 0
        result.append(mod_q(ai + bi, q))

    return result


def poly_sub_generative(a, b, q):
    """Subtract polynomial b from a (possibly different lengths) modulo q.

    The shorter polynomial is treated as if padded with zeros.
    """
    result = []

    length = max(len(a), len(b))

    for i in range(length):
        ai = a[i] if i < len(a) else 0
        bi = b[i] if i < len(b) else 0
        result.append(mod_q(ai - bi, q))

    return result


def negacyclic_mul(a, b, q):
    """Multiply two polynomials in Z_q[x]/(x^2 + 1), i.e. only for n = 2.

    (a0 + a1*x)(b0 + b1*x) = a0*b0 + (a0*b1 + a1*b0)*x + a1*b1*x^2,
    and since x^2 = -1, the x^2 term moves into the constant term with a minus sign:
    result = (a0*b0 - a1*b1) + (a0*b1 + a1*b0)*x   (mod q)
    """
    # ordinary product: coefficients of x^0, x^1, x^2
    listt = [a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1]]
    # x^2 = -1, so the x^2 coefficient changes sign
    listt[2] *= -1
    # fold x^2 term into the constant term; result has degree < 2
    result = [listt[0] + listt[2], listt[1]]

    # reduce each coefficient modulo q
    for i in range(len(result)):
        result[i] = mod_q(result[i], q)

    return result


def negacyclic_mul_generative(a, b, q):
    """Multiply two polynomials in Z_q[x]/(x^n + 1) for any n.

    a and b must both have n coefficients. Uses x^n = -1, so a term x^k
    with k >= n becomes -x^(k-n) ("negacyclic wrap-around").
    """
    n = len(a)

    # Step 1: ordinary polynomial product, degree up to 2n - 2
    full = [0] * (2*n - 1)
    for i in range(n):
        for j in range(n):
            # a_i * x^i  times  b_j * x^j  contributes to x^(i+j)
            full[i + j] += a[i] * b[j]

    # Step 2: reduce modulo x^n + 1
    result = [0] * n
    for k in range(2*n - 1):
        if k < n:
            # powers below n stay where they are
            result[k] += full[k]
        else:
            # x^k = x^(k-n) * x^n = -x^(k-n): wrap around with a minus sign
            result[k - n] -= full[k]

    # Step 3: reduce each coefficient modulo q
    for i in range(n):
        result[i] = mod_q(result[i], q)

    return result


def generate_public_value(a, s, e, q):
    """Compute the public value t = a*s + e in Z_q[x]/(x^2 + 1).

    a: public polynomial, s: secret, e: small error.
    Note: uses negacyclic_mul, so it works only for n = 2.
    """
    return poly_add(negacyclic_mul(a, s, q), e, q)

polynomial = [1, 2] # one polynomial
polynomial_vector = [[1, 2], [3, 4]] # vector of polynomials
polynomial_matrix = [[[1, 2], [3, 4], [5, 6]], # matrix of polynomials
                     [[7, 8], [9, 10], [11, 12]],
                     [[13, 14], [15, 16], [17, 18]]]

class P:
    """One polynomial, stored as a list of coefficients [c0, c1, ...] = c0 + c1*x + ..."""

    def __init__(self, coeffs):
        """Store the coefficient list of the polynomial."""
        self.coeffs = coeffs

    def __len__(self):
        """Return the number of coefficients."""
        return len(self.coeffs)
    
    def __repr__(self):
        """Return a readable text form of the polynomial."""
        if(len(self.coeffs) > 0):
            return f"Polynomial: {self.coeffs}"
        else:
            return "Polynomial is empty"

class P_V:
    """Vector of polynomials: a list of P objects."""

    def __init__(self, pols):
        """Store the list of polynomials (P objects)."""
        self.pols = pols

    def __len__(self):
        """Return the number of polynomials in the vector."""
        return len(self.pols)
    
    def __repr__(self):
        """Return the vector as text: coefficient lists separated by commas."""
        result = ""

        for i in range(len(self.pols) - 1):
            result += str(self.pols[i].coeffs) + ", "

        if(len(self.pols) > 0):
            return "Vector of polynomials: " + result + str(self.pols[len(self.pols) - 1].coeffs)
        else:
            return "Vector is empty" 

class P_M:
    """Matrix of polynomials: a list of rows, each row is a P_V vector."""

    def __init__(self, vecs):
        """Store the list of rows (P_V objects)."""
        self.vecs = vecs

    def __len__(self):
            """Return the number of rows in the matrix."""
            return len(self.vecs)
    
    def __repr__(self):
        """Return the matrix as text, one row of coefficient lists per line."""
        result = ""

        for i in range(len(self.vecs) - 1):
            coeffs_row = [p.coeffs for p in self.vecs[i].pols] # list of polynomials in one row
            result += str(coeffs_row) + ",\n"

        if(len(self.vecs) > 0):
            coeffs_row = [p.coeffs for p in self.vecs[len(self.vecs) - 1].pols]
            return "Matrix of polynomials:\n" + result + str(coeffs_row)
        else:
            return "Matrix is empty" 

def matrix_vector_mult(a, b, q): # a - matrix, b - vector
    """Multiply a matrix of polynomials (P_M) by a vector of polynomials (P_V) modulo q.

    Result row i = sum over j of a[i][j] * b[j] in Z_q[x]/(x^2 + 1), returned as P_V.
    Note: uses negacyclic_mul and poly_add, so it works only for n = 2.
    """
    la = len(a)
    lb = len(b) # ?
    n = len(b.pols[0].coeffs)
    result_pols = []

    for i in range(la):
        row_sum = [0] * n
        for j in range(lb):
            a_ij = a.vecs[i].pols[j].coeffs
            b_j = b.pols[j].coeffs
            prod = negacyclic_mul(a_ij, b_j, q)
            row_sum = poly_add(row_sum, prod, q)
        result_pols.append(P(row_sum))

    return P_V(result_pols)

def recover_secret_bruteforce(a, t, q, secret_values, error_bound):
    """Find all candidate secrets s' consistent with the public data by exhaustive search.

    Tries every tuple from secret_values^n (n = len(t)) and keeps those for which
    every coefficient of the centered residual t - a*s' (mod q) has absolute value
    <= error_bound. Returns the list of valid candidates as tuples.
    """
    candidates = []
    # secret_values - f.e. {-1, 0, 1}
    # len(t) - length of t, f.e. len([1, 2]) = 2 - (1 + 2x)
    for candidate in product(secret_values, repeat=len(t)):
        # calculate t - a * s'
        residual = centered_mod_poly(poly_sub_generative(t, negacyclic_mul_generative(a, candidate, q), q), q)
        # check if candidate value <= B
        if max(abs(x) for x in residual) <= error_bound:
            candidates.append(candidate)
    return candidates

SECRET_VALUES = (-1, 0, 1)

def all_valid_secrets(n):
    """returns all 3^n (values -1, 0, 1) possible secrets with n coefficients"""
    # e.g. all_valid_secrets(1)
    # [(-1,), (0,), (1,)]   
    # all_valid_secrets(2)
    # [(-1, -1), (-1, 0), (-1, 1),
    #  ( 0, -1), ( 0, 0), ( 0, 1),
    #  ( 1, -1), ( 1, 0), ( 1, 1)]  

    # Cartesian product: all possible combinations of elements from sets with size of n
    # returns list of tuples
    return list(product(SECRET_VALUES, repeat=n))

BITS_PER_COEFF = 2

COEFF_TO_BITS = {
    -1: "00",
    0: "01",
    1: "10"
}

def encode_coefficient(value):
    """returns bits from a coefficient"""
    if value not in COEFF_TO_BITS:
        raise ValueError(f"Coefficient should be -1, 0, or 1, got {value!r}")
    return COEFF_TO_BITS[value]

# .items() return pairs (key, value); take those values and put them in reverse to another dictionary
BITS_TO_COEFF = {bits: value for value, bits in COEFF_TO_BITS.items()}

def decode_coefficient(bits):
    """returns one coefficient from given bits"""
    if bits not in BITS_TO_COEFF:
        raise ValueError(f"Bit string should be 00, 01 or 10, got {bits!r}")
    return BITS_TO_COEFF[bits]

def encode_secret(secret):
    """encodes a tuple of coefficients to one bit string"""
    return "".join(encode_coefficient(value) for value in secret)

def decode_secret(bitstring):
    """returns tuple of coefficients from a bit string"""
    # check if length of bit string is even
    if len(bitstring) % BITS_PER_COEFF != 0:
        raise ValueError(f"Bit string length must be even, got {len(bitstring)}")
    # any() returns True if >=1 symbols are wrong
    if any(c not in "01" for c in bitstring):
        raise ValueError(f"Values should be 0 or 1, got {bitstring!r}")

    # list of strings
    blocks = [
        # string slice from i to i + BITS_PER_COEFF
        bitstring[i:i + BITS_PER_COEFF]
        # numbers from 0 to length of bit string with a step BITS_PER_COEFF
        for i in range(0, len(bitstring), BITS_PER_COEFF)
    ]

    return tuple(decode_coefficient(block) for block in blocks)

def predicate(a, t, q, candidate, error_bound):
    """Return True if ||t - a*candidate||_inf <= error_bound (mod q, centered)."""
    residual = centered_mod_poly(poly_sub_generative(t, negacyclic_mul_generative(a, candidate, q), q), q)
    return max(abs(r) for r in residual) <= error_bound

def find_marked_states(a, t, q, error_bound):
    """Return (valid_candidates, marked_states) for the toy instance.

    valid_candidates: secrets s' with ||t - a * s'||_inf <= error_bound (_inf - infinity norm, max norm)
    marked_states:    the same secrets encoded as bit strings for the oracle
    """

    candidates = all_valid_secrets(len(a))

    # list of tuples, e.g. (-1, 1)
    valid_candidates = []
    for s in candidates:
        if predicate(a, t, q, s, error_bound):
            valid_candidates.append(s)

    # list of strings, e.g. "1000"
    marked_states = []
    for s in valid_candidates:
        marked_states.append(encode_secret(s))

    return valid_candidates, marked_states

def optimal_num_iterations(marked_states):
    """Near-optimal number of Grover iterations for M marked states among N = 2^m."""
    if len(marked_states) == 0:
        return 0
    # number of marked states
    M = len(marked_states)
    # size of the Hilbert space (m qubits)
    N = 2 ** len(marked_states[0])
    theta = math.asin(math.sqrt(M / N))
    return round(math.pi / (4 * theta) - 0.5)

def constraint_oracle(a, t, q, B):
    """Phase oracle: multiplies every marked basis state by -1."""

    num_qubits = len(a) * BITS_PER_COEFF
    oracle = QuantumCircuit(num_qubits, name="Oracle")

    _, marked_states = find_marked_states(a, t, q, B)

    for target in marked_states:
        # list of numbers of qubits to flip with X gate
        zeros = []
        for i, bit in enumerate(target):
            if bit == "0":
                # flip string because Qiskit uses little-endian, e.g. "1000" --> "0001"
                zeros.append(num_qubits - i - 1)

        if zeros:
            # oracle can work with a list of numbers of qubits to affect
            # turn target into |11...1>
            # don't use append, because Qiskit already has implemented function for X gate
            oracle.x(zeros)
        # MCMTGate() - constructor for controlled gates: accepts the gate, the amount of control and target qubits
        # MCMTGate() doesn't affect qubits yet
        # append() - adds gate to circuit, doesn't affect qubits yet
        oracle.append(MCMTGate(ZGate(), num_qubits - 1, 1), range(num_qubits))
        if zeros:
            oracle.x(zeros)

    return oracle

def build_final_circuit(oracle, marked_states, num_iterations=None):
    """H on all qubits, then num_iterations Grover iterations, then measurement.

    If num_iterations is None, the optimal number is used.
    """
    if num_iterations is None:
        num_iterations = optimal_num_iterations(marked_states)

    # create Grover operator: oracle + diffusion    
    grover_orac_dif = grover_operator(oracle)
    final_circuit = QuantumCircuit(oracle.num_qubits, name="Final circuit")
    # first Hadamard gate
    # range() - which qubits the gate will affect (here all)
    final_circuit.h(range(oracle.num_qubits))
    for _ in range(num_iterations):
        # inplace means compose() will change final_circuit, otherwise it would return a copy
        final_circuit.compose(grover_orac_dif, inplace=True)

    # measure_all() adds instruction to measure qubits but DON'T measure them
    final_circuit.measure_all()
    
    return final_circuit

# ReadoutError - qubit measurement error
from qiskit_aer.noise import NoiseModel, depolarizing_error, ReadoutError

# p1 - probability of error on one-qubit gate
# p2 - probability of error on two-qubit gate
# p_readout - qubit measurement error
# FakeBrisbane has similar function but with different parameters for each gate and qubit
def synthetic_noise(p1, p2, p_readout):
    """Simple noise model: depolarizing errors on gates + readout error."""
    noise = NoiseModel()
    # add one-qubit gate error
    # depolarization - simpliest error when the state of a qubit is replaced by another with probability p
    noise.add_all_qubit_quantum_error(depolarizing_error(p1, 1), ["x", "sx", "rz", "h"])
    # add two-qubits gate error
    noise.add_all_qubit_quantum_error(depolarizing_error(p2, 2), ["cx", "ecr"])
    # add quibit measurement error
    noise.add_all_qubit_readout_error(ReadoutError([[1 - p_readout, p_readout],
                                                    [p_readout, 1 - p_readout]]))
    return noise