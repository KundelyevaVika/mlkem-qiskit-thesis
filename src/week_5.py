# there's also Jupyter notebook for this week

from week_2 import generate_public_value

cases = [
    ([4, 5], [1, -1],  [-1, 1],  [1, 2]), 
    ([3, 2], [1, 1],   [0, -1],  [1, 4]),
    ([2, 6], [-1, 0],  [1, 0],   [6, 1]),
    ([5, 3], [0, 1],   [1, -1],  [5, 4]),
    ([1, 0], [1, -1],  [0, 0],   [1, 6]), 
    ([6, 6], [-1, -1], [1, 1],   [1, 3]),
    ([2, 3], [1, 0],   [-1, -1], [1, 2]),
]

for a, s, e, expected in cases:
    t = generate_public_value(a, s, e, 7)
    status = "OK" if t == expected else "FAIL"
    print(f"a = {a} s = {s} e = {e} -> t = {t}, expected = {expected}  {status}")