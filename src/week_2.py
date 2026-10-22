def mod_q(x, q):
    return x % q

def centered_mod(x, q):
    r = x % q
    if r > q // 2:
        r -= q
    return r

def centered_mod_poly(poly, q):
    a = []
    for x in poly:
        r = x % q
        if r > q // 2:
            r -= q
        a.append(r)
    return a
    
def poly_add(a, b, q):
    result = []

    for x, y in zip(a, b):
        result.append(mod_q(x + y, q))
        
    return result

def poly_sub(a, b, q):
    result = []

    for x, y in zip(a, b):
        result.append(mod_q(x - y, q))
        
    return result

def poly_add_generative(a, b, q):
    result = []

    length = max(len(a), len(b))

    for i in range(length):
        ai = a[i] if i < len(a) else 0
        bi = b[i] if i < len(b) else 0
        result.append(mod_q(ai + bi, q))
        
    return result

def poly_sub_generative(a, b, q):
    result = []

    length = max(len(a), len(b))

    for i in range(length):
        ai = a[i] if i < len(a) else 0
        bi = b[i] if i < len(b) else 0
        result.append(mod_q(ai - bi, q))
        
    return result

def negacyclic_mul(a, b, q):
    listt = [a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1]]
    listt[2] *= -1
    result = [listt[0] + listt[2], listt[1]]

    for i in range(len(result)):
        result[i] = mod_q(result[i], q)

    return result

def negacyclic_mul_generative(a, b, q):
    n = len(a)

    full = [0] * (2*n - 1) 
    for i in range(n):
        for j in range(n):
            full[i + j] += a[i] * b[j]

    result = [0] * n
    for k in range(2*n - 1):
        if k < n:
            result[k] += full[k]
        else:
            result[k - n] -= full[k]
    
    for i in range(n):
        result[i] = mod_q(result[i], q)

    return result

def generate_public_value(a, s, e, q):
    return poly_add(negacyclic_mul(a, s, q), e, q)