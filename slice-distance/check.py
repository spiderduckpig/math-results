# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Check small minimum supports by systematic encoding and coordinate symmetry.

Every word of a fixed composition occurs equally often in a random translate of
any chosen information set. Thus a word in the evaluation code of weight <= D
has a permuted copy of information weight at most floor(D*rank/length).
This tests the minimum and all equality cases, not just selected polynomials.
"""

from functools import reduce
from itertools import combinations, product
from math import comb
from operator import and_, xor


def words(k):
    if not any(k):
        yield ()
        return
    for c, count in enumerate(k):
        if count:
            new = list(k)
            new[c] -= 1
            for w in words(new):
                yield (c, *w)


def indicators(k):
    out = [[0] * sum(k) for _ in k]
    for j, w in enumerate(words(k)):
        for i, c in enumerate(w):
            out[c][i] |= 1 << j
    return out, j + 1


def patterns(cols, d):
    for sites in combinations(range(len(cols[0])), d):
        for symbols in product(range(len(cols)), repeat=d):
            yield reduce(and_, (cols[c][i] for c, i in zip(symbols, sites)))


def systematic(rows):
    basis = {}
    for r in rows:
        while r:
            b = r.bit_length() - 1
            if b in basis:
                r ^= basis[b]
            else:
                basis[b] = r
                break
    for b in sorted(basis):
        for c, current in basis.items():
            if c != b and (current >> b) & 1:
                basis[c] ^= basis[b]
    info = sum(1 << b for b in basis)
    assert all(v & info == 1 << b for b, v in basis.items())
    return list(basis.values()), info


def check(k, d, rows=None, space="polynomial"):
    n, m = sum(k), min(k)
    assert 1 <= d <= m and len(k) >= 2
    cols, N = indicators(k)
    if rows is None:
        # Lower degrees are sums over all completions on a fixed set of d sites.
        rows = patterns(cols, d)
    generators, info = systematic(rows)
    D = comb(m, d) * N // comb(n, d)
    assert D * comb(n, d) == comb(m, d) * N
    expected = {
        reduce(and_, (cols[a][i] for i in sites))
        for a, r in enumerate(k)
        if r == m
        for sites in combinations(range(n), d)
    }
    if len(k) == 2:
        # Use one minority symbol. At the balanced or odd middle layer,
        # agreement on d+1 sites can also be optimal.
        assert k[0] == m
        if n == 2 * m and d < m:
            D = 2 * comb(n - d - 1, m - d - 1)
            expected = set()
        if n <= 2 * m + 1 and d < m:
            for sites in combinations(range(n), d + 1):
                expected.add(
                    reduce(and_, (cols[0][i] for i in sites))
                    | reduce(and_, (cols[1][i] for i in sites))
                )
    elif n == 3:
        expected = {(1 << a) | (1 << b) for a, b in combinations(range(N), 2)}
    assert all(word.bit_count() == D for word in expected)
    # Every minimizer should be in this code. Check even the ones whose
    # information weight exceeds the search bound.
    for word in expected:
        assert reduce(xor, (v for v in generators if word & info & v), 0) == word
    radius = D * len(generators) // N
    trials = sum(comb(len(generators), j) for j in range(1, radius + 1))
    print(
        space,
        k,
        "d",
        d,
        "length",
        N,
        "rank",
        len(generators),
        "min",
        D,
        "radius",
        radius,
        "tests",
        trials,
        flush=True,
    )
    if trials > 10_000_000:
        raise RuntimeError("case too large")
    tested = set()
    for j in range(1, radius + 1):
        for selected in combinations(generators, j):
            word = reduce(xor, selected)
            if word.bit_count() <= D:
                assert word in expected, (k, d, word)
                tested.add(word)
    assert tested == {w for w in expected if (w & info).bit_count() <= radius}


def matchings(items, t):
    if t == 0:
        yield ()
    elif len(items) >= 2 * t:
        a = items[0]
        yield from matchings(items[1:], t)
        for j in range(1, len(items)):
            for pairs in matchings(items[1:j] + items[j + 1 :], t - 1):
                yield ((a, items[j]), *pairs)


def swap_kernel(k, d):
    """Orthogonal complement of the span of all (d+1)-swap cubes over F_2."""
    words_ = list(words(k))
    index = {w: i for i, w in enumerate(words_)}

    def cubes():
        for pairs in matchings(tuple(range(sum(k))), d + 1):
            for w in words_:
                if not all(w[a] < w[b] for a, b in pairs):
                    continue
                vertices = [list(w)]
                for a, b in pairs:
                    new = []
                    for v in vertices:
                        z = v.copy()
                        z[a], z[b] = z[b], z[a]
                        new.append(z)
                    vertices.extend(new)
                yield sum(1 << index[tuple(v)] for v in vertices)

    basis, pivots = systematic(cubes())
    for j in range(len(words_)):
        if (pivots >> j) & 1:
            continue
        v = (1 << j) | sum(b & pivots for b in basis if (b >> j) & 1)
        assert all((v & b).bit_count() % 2 == 0 for b in basis)
        yield v


def odd_prime(k, d, p):
    """A second implementation using ordinary elimination over F_p."""
    wrds = list(words(k))
    length = len(wrds)
    n = sum(k)
    M = comb(min(k), d) * length // comb(n, d)
    basis = {}
    expected = set()
    for sites in combinations(range(n), d):
        for values in product(range(len(k)), repeat=d):
            v = [int(tuple(w[i] for i in sites) == values) for w in wrds]
            if len(set(values)) == 1 and k[values[0]] == min(k):
                expected.add(tuple(v))
            for j, row in basis.items():
                if v[j]:
                    v = [(a - v[j] * b) % p for a, b in zip(v, row)]
            j = next((i for i, a in enumerate(v) if a), None)
            if j is None:
                continue
            inv = pow(v[j], -1, p)
            v = [a * inv % p for a in v]
            for i, row in basis.items():
                if row[j]:
                    basis[i] = [(a - row[j] * b) % p for a, b in zip(row, v)]
            basis[j] = v
    for j, v in basis.items():
        assert all(v[i] == int(i == j) for i in basis)
    rows = list(basis.values())
    r = M * len(rows) // length
    tested = 0
    for s in range(1, r + 1):
        for chosen in combinations(rows, s):
            for coeff in product(range(1, p), repeat=s - 1):
                # Divide by the first nonzero pivot. All minimizers in
                # these cases must then be indicators.
                w = chosen[0]
                for j, c in enumerate(coeff):
                    w = [(a + c * b) % p for a, b in zip(w, chosen[j + 1])]
                if sum(x != 0 for x in w) <= M:
                    assert tuple(w) in expected
                tested += 1
    print("F", p, k, "degree", d, "minimum", M, "normalized tests", tested)


def rank_q(removed):
    from fractions import Fraction

    pivots = {}
    for row in combinations(range(4), 2):
        if row in removed:
            continue
        v = [Fraction(i in row) for i in range(4)]
        for i in range(4):
            if v[i]:
                if i not in pivots:
                    pivots[i] = [a / v[i] for a in v]
                    break
                v = [a - b * v[i] for a, b in zip(v, pivots[i])]
    return len(pivots)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for k, d in [
        ((2, 2), 1),
        ((2, 3), 1),
        ((2, 4), 1),
        ((3, 3), 1),
        ((3, 3), 2),
        ((3, 4), 2),
        ((3, 5), 2),
        ((4, 4), 3),
        ((4, 5), 3),
        ((4, 6), 3),
    ]:
        check(k, d)
    for k in [
        (1, 1, 1),
        (1, 1, 2),
        (1, 1, 1, 1),
        (1, 2, 2),
        (2, 2, 2),
        (2, 2, 3),
        (2, 3, 3),
        (1, 1, 1, 3),
        (1, 2, 2, 3),
    ]:
        check(k, min(k))
    for k, d in [
        ((1, 1, 2), 1),
        ((2, 2, 2), 1),
        ((2, 2, 2), 2),
        ((2, 2, 3), 2),
        ((1, 1, 1, 2), 1),
    ]:
        check(k, d, swap_kernel(k, d), "swap")
    odd_prime((2, 2, 2), 2, 3)
    odd_prime((2, 2, 2), 1, 5)
    odd_prime((1, 1, 1, 1), 1, 3)
    # Boundary inclusion matrix over F_2. Sum all subsets of its eight columns.
    cols, N = indicators((4, 4))
    columns = cols[0]
    values = {
        reduce(xor, subset, 0)
        for size in range(9)
        for subset in combinations(columns, size)
    }
    assert (
        N == 70 and len(values) == 128 and min(x.bit_count() for x in values if x) == 32
    )
    # At n=4 the four pair rows surviving the deletion have rational rank 3.
    assert rank_q(()) == 4
    assert all(rank_q((r,)) == 4 for r in combinations(range(4), 2))
    assert rank_q(((0, 1), (2, 3))) == 3
    print("All checks passed.")
