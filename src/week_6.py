# there's also Jupyter notebook for this week

from itertools import product
from week_2 import negacyclic_mul_generative, poly_sub_generative, centered_mod_poly
import time

def recover_secret_bruteforce(a, t, q, secret_values, error_bound):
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

a, t, q = [4, 5], [1, 2], 7
print(recover_secret_bruteforce(a, t, q, [-1, 0, 1], 1))

q = 7
cases = [
    # last tuple is for the right asnwers
    
    # n = 2 
    ([4, 5],       [1, 2],     [(1, -1)]),
    ([6, 6],       [1, 3],     [(-1, -1)]),
    # n = 3
    ([1, 2, 3],    [4, 2, 0],  [(1, -1, 0)]),
    ([2, 5, 1],    [5, 3, 3],  [(-1, 1, 0), (0, 1, -1), (1, 0, 1)]),
    # n = 4
    ([1, 2, 3, 4], [3, 6, 3, 2], [(-1, 1, 1, 1), (0, 0, 1, 1), (1, -1, 0, 1), (1, 0, -1, 0)]),
    ([5, 0, 2, 6], [0, 1, 4, 3], [(-1, -1, 1, 1), (0, 1, 1, -1), (1, -1, -1, 0)]),
    # n = 5
    ([1, 2, 3, 4, 5], [3, 5, 2, 2, 4], [(-1, 1, 1, 0, 1), (1, -1, 0, 1, 0), (1, 0, -1, 1, -1), 
                                        (1, 0, 0, -1, 0), (1, 1, -1, 0, -1)]),
    ([6, 1, 4, 2, 3], [0, 3, 4, 0, 5], [(-1, -1, -1, 0, 0), (-1, 1, 0, -1, 1), (0, 0, 1, 1, 0), (0, 1, -1, 1, 1),
                                         (1, 0, -1, 0, 0), (1, 0, 1, -1, 1)]),
]

for a, t, expected in cases:
    t0 = time.perf_counter()
    # mean time
    for _ in range(1000):
        found = recover_secret_bruteforce(a, t, q, [-1, 0, 1], 1)
    print(f"elapsed time: {(time.perf_counter() - t0) * 1e6 /1000 :.1f}")
    print(a, t, found, "OK" if found == expected else f"FAIL, expected {expected}")