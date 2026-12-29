# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Reproduce the two small enumerations in the box-coloring proof.

This uses a power table for GF(8) and the constant coefficient for trace.
Labels in the code are indexed from 0. There are no input files.
"""

from itertools import product

# Powers a^0,...,a^6 modulo a^3+a+1, using the basis (1, a, a^2).
EXP = (1, 2, 4, 3, 6, 7, 5)
K = range(8)
BITS = (0, 1)
P = range(4)


def pairing(x, y):
    """Tr(x H(y)), where H is inversion fixing zero."""
    if not x or not y:
        return 0
    return EXP[(EXP.index(x) - EXP.index(y)) % 7] & 1


def g(x):
    return pairing(1, x)


def phi(i, u):
    j = (i + 1) % 4
    a, b = (k for k in P if k not in (i, j))
    return pairing(u[j] ^ u[a], u[a] ^ u[b])


def beta(i, labels):
    x, y, z = labels
    return (i == 0 or i == 3) ^ ((x + (y ^ (i == 2)) + z) >= 2)


def three(i, labels):
    js = [j for j in P if j != i]
    choices = set()
    for c, d in product(BITS, range(1, 8)):
        pools = []
        for t in labels:
            target = c ^ t ^ (sum(labels) % 2)
            pool = [v for v in K if g(v) == g(v ^ d) == target]
            assert len(pool) <= 2
            pools.append(pool)
        for vs in product(*pools):
            u = [0] * 4
            for r, v in zip(js, vs):
                u[r] = v
            initial = [phi(j, u) for j in js]
            u[i] = d
            if [phi(j, u) for j in js] == initial:
                choices.add(sum(initial) % 2)
    assert choices == {1 ^ beta(i, labels) ^ (sum(labels) % 2)}
    return choices.pop()


def four():
    results = set()
    for t in product(BITS, repeat=4):
        beta_values = [beta(i, t[:i] + t[i + 1 :]) for i in P]
        target = [(t[i] + sum(beta_values) - beta_values[i]) % 2 for i in P]
        for xyz in product(K, repeat=3):
            u = (0, *xyz)
            if [phi(i, u) for i in P] != target:
                continue
            colors = {
                g(u[a] ^ u[b]) ^ t[a] ^ t[b] ^ (sum(t) % 2) for a in P for b in range(a)
            }
            if len(colors) == 1:
                c = colors.pop()
                assert c != t[0] ^ t[1]
                results.add(("".join(map(str, t)), c))
    assert results == {("0101", 0), ("1010", 0)}
    return sorted(results)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for z in range(1, 8):
        for x in K:
            assert pairing(z, x) ^ pairing(z, x ^ z) == 1
        for t in BITS:
            a, b, c, d = (x for x in K if pairing(z, x) == t)
            assert a ^ b ^ c ^ d != 0
    for i in P:
        print(i + 1, "".join(str(three(i, t)) for t in product(BITS, repeat=3)))
    print(four())
