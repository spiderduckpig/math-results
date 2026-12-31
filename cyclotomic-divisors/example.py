# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///


"""Check the counterexample in the paper by integer arithmetic.

The large polynomial is processed by residue class. The calculation only
needs a few arrays of length O(pq), even when pqr is much larger.
"""

from math import isqrt, prod


def is_prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def expand(numerator, denominator):
    """Coefficients of prod(1-X^a)/prod(1-X^b), known to be a polynomial."""
    a = [1] + [0] * sum(numerator)
    for h in numerator:
        for j in range(len(a) - 1, h - 1, -1):
            a[j] -= a[j - h]
    for h in denominator:
        for j in range(h, len(a)):
            a[j] += a[j - h]
    size = 1 + sum(numerator) - sum(denominator)
    assert size > 0 and a[size - 1] and not any(a[size:])
    return a[:size]


def height(a, b, m, r):
    """Height, first maximizing index and coefficient of A(X)B(X^r)/(1-X^m)."""
    assert len(a) <= r
    sums = [0] * m
    best = (0, 0, 0)
    for k, bk in enumerate(b):
        if not bk:
            continue
        for j, aj in enumerate(a):
            if not aj:
                continue
            index = k * r + j
            u = index % m
            sums[u] += bk * aj
            if abs(sums[u]) > best[0]:
                best = abs(sums[u]), index, sums[u]
    assert not any(sums)
    return best


def three_products(p, q, r):
    assert p < q < r and all(is_prime(t) for t in (p, q, r))
    m = p * q
    assert r > 2 * m
    v = expand([p, q], [1, 1])
    v2 = expand([p, p, q, q], [1] * 4)
    u = expand([1, 1, m], [p, q])
    uc = expand([1] * 3 + [m, m], [p, p, q, q])
    u2 = expand([1] * 4 + [m, m], [p, p, q, q])
    return height(u2, v, m, r), height(v2, u, m, r), height(uc, v, m, r)


def small_factors(n):
    """Compute the cyclotomic factors with constant term +1."""
    cyclotomics = {}
    for d in range(1, n + 1):
        if n % d:
            continue
        powers = [1] + [0] * (d - 1) + [-1]
        for k in range(1, d):
            if d % k == 0:
                g = cyclotomics[k]
                assert g[0] == 1
                for i in range(len(powers)):
                    for j in range(1, min(i, len(g) - 1) + 1):
                        powers[i] -= g[j] * powers[i - j]
        while not powers[-1]:
            powers.pop()
        cyclotomics[d] = powers
    return cyclotomics


def direct(factors, indices):
    """Independently multiply the cyclotomic factors at small orders."""
    f = [1]
    for d in indices:
        powers = factors[d]
        out = [0] * (len(f) + len(powers) - 1)
        for i, value in enumerate(f):
            for j, coeff in enumerate(powers):
                out[i + j] += value * coeff
        f = out
    j = max(range(len(f)), key=lambda i: abs(f[i]))
    return abs(f[j]), j, f[j]


if __name__ == "__main__":
    for p, q, r in [(3, 5, 31), (3, 7, 43), (5, 7, 73)]:
        n = p * q * r
        factors = small_factors(n)
        pair_orders = [p * q, p * r, q * r]
        check = (
            direct(factors, [1] + pair_orders),
            direct(factors, [p, q, r, n]),
            direct(factors, pair_orders),
        )
        assert check == three_products(p, q, r)
    print("Direct polynomial checks passed at 3 small orders.")
    primes = (89, 127, 33871)
    even, odd, third = three_products(*primes)
    assert even == (963336, 3194937, -963336)
    assert odd == (964827, 70147021, 964827)
    assert third == (968725, 3432085, -968725)
    assert third[0] > max(even[0], odd[0])
    print("n =", prod(primes))
    print("Product  Height  First index  Coefficient")
    for name, row in zip(("-E", "O", "F"), (even, odd, third)):
        print(f"{name:7} {row[0]:7} {row[1]:12} {row[2]:12}")
