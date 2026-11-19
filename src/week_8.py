from itertools import product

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