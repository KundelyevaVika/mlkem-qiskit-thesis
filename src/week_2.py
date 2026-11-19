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