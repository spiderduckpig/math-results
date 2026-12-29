# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///


"""Finite checks for Sparse sums of dilates in prime fields."""

from collections import Counter
from itertools import pairwise, product
from math import gcd, isqrt
from random import Random

P = 100_049
F = [
    (P, 17682, 0, -1),
    (P, 25978, 1, 1),
    (100_069, 60364, 0, -1),
    (100_069, 61527, 1, 1),
]


def signed(n, p):
    return (n + p // 2) % p - p // 2


def path(p, root, a, b, length, denom, negative):
    # The power in Section 2 is theta = -lambda, here +/-root/denom.
    theta = (-1 if negative else 1) * root * pow(denom, -1, p) % p
    v = 719
    # Use unequal sides and recover coordinates by searching short
    # representatives, without using the relation for the actual steps.
    L = length
    H = (L + 1) // 2
    assert 3 * L * L + 3 * L * H + 3 * H * H < p

    def coords(x):
        items = []
        for j in range(-H, H + 1):
            i = signed(x * pow(v, -1, p) - j * root, p)
            if abs(i) <= L:
                items.append((i, j))
        assert len(items) == 1
        return items[0]

    cols = []
    steps = 0
    for j in range(3):
        w = v * pow(theta, j, p) % p
        # A dense set of times whose images lie in one box.
        interval = list(range(-L, L + 1))
        E = [n for n in interval if n % denom**j == 0 and abs(n) <= H]
        b_j = min(y - x for x, y in pairwise(E))
        diff = {y - x for x in E for y in E}
        assert all(any(t - c in diff for c in range(b_j + 1)) for t in range(H + 1))
        u, z = coords(w * b_j)
        cols.append((b_j, u, z))
        for t in range(H // b_j + 1):
            assert coords(w * b_j * t) == (t * u, t * z)
            steps += 1
    # Take the signed minors and factor out their common content.
    coeff = [
        d
        * (
            cols[(i + 1) % 3][1] * cols[(i + 2) % 3][2]
            - cols[(i + 1) % 3][2] * cols[(i + 2) % 3][1]
        )
        for i, (d, _, _) in enumerate(cols)
    ]
    assert sum(c * theta**i for i, c in enumerate(coeff)) % p == 0
    common = gcd(*coeff) * (1 if coeff[2] > 0 else -1)
    assert [c // common for c in coeff] == [
        -b,
        (-1 if not negative else 1) * a * denom,
        denom**2,
    ]
    return steps


def carries():
    # Nominal properness alone does not suffice. This path stays in
    # a proper box, but the enlarged box has a short relation.
    coords = {x + 49 * y: (x, y) for x in range(-24, 25) for y in range(-5, 6)}
    assert len(coords) == 49 * 11 and all(9 * j in coords for j in range(25))
    assert coords[27] == (-22, 1) != (27, 0)
    assert 25 + 49 * 0 == -24 + 49 * 1


def forward(p, root, a, b, denom, rng):
    # M_theta acts on columns of signed residues of x and theta*x.
    # Use two different nonidentity multipliers, one with denominator.
    A = rng.sample(list(product(range(-4, 5), repeat=2)), 20)
    A.append((5, -4))
    secret = 7921
    U = [(i + j * root) * pow(secret, -1, p) % p for i, j in A]
    # Rectify both 1 and root by the same short multiplier.
    h = min(
        range(1, 500),
        key=lambda d: max(d, abs(signed(d * root, p)), abs(signed(d * root * root, p))),
    )
    ell = signed(root * h, p)
    secret = secret * h % p
    cols = [(signed(secret * x, p), signed(secret * root * x, p)) for x in U]
    assert cols == [(i * h + j * ell, i * ell + j * (a * ell + b * h)) for i, j in A]
    values = {}
    inverse = {}
    for i, j, k in product(range(len(A)), repeat=3):
        x, y, z = cols[i], cols[j], cols[k]
        # x + (1+root)y + root*z/denom
        weighted = (
            (denom * (x[0] + y[0] + y[1]) + z[1]),
            (denom * (x[1] + y[1] + b * y[0] + a * y[1]) + b * z[0] + a * z[1]),
        )
        residue = (U[i] + (1 + root) * U[j] + root * U[k] * pow(denom, -1, p)) % p
        expected = tuple(
            signed(t * denom * residue, p) for t in (secret, secret * root)
        )
        assert weighted == expected
        assert values.setdefault(residue, weighted) == weighted
        assert inverse.setdefault(weighted, residue) == residue
    assert len(values) < len(U) ** 3
    return len(U) ** 3


def cubic(p, root, rng):
    assert all(p % d for d in range(2, isqrt(p) + 1))
    assert (root**3 - 2) % p == 0
    # A cubic test catches taking a transpose in the field action.
    C = rng.sample(list(product(range(-4, 5), repeat=3)), 26)
    U = [(x + y * root + z * root**2) % p for x, y, z in C]
    cols = [tuple(signed(u * root**j, p) for j in range(3)) for u in U]
    assert cols == [
        (
            x + root * y + root**2 * z,
            2 * z + root * x + root**2 * y,
            2 * y + 2 * root * z + root**2 * x,
        )
        for x, y, z in C
    ]

    def times_r(v):
        return (v[1], v[2], 2 * v[0])

    distinct = set()
    vectors = set()
    for i, j, k in product(range(len(C)), repeat=3):
        image = (U[i] + root * U[j] + root * root * U[k]) % p
        w = tuple(
            sum(row)
            for row in zip(cols[i], times_r(cols[j]), times_r(times_r(cols[k])))
        )
        assert all((image * root**d - w[d]) % p == 0 for d in range(3))
        distinct.add(image)
        vectors.add(w)
    assert len(distinct) == len(vectors)
    return len(C) ** 3


def backward(p, root, a, b, rng):
    # Two independent coordinates in the ring Z[theta]. Each point
    # is also embedded in the number field using weights 1 and 100.
    V = rng.sample(list(product(range(-1, 2), repeat=4)), 17)

    def ev(x):
        return (x[0] + root * x[1]) % p, (x[2] + root * x[3]) % p

    def tr(z):
        return b * z[1], z[0] + a * z[1], b * z[3], z[2] + a * z[3]

    def field(w):
        return w[0] + 100 * w[2], w[1] + 100 * w[3]

    # Cover every possible difference, with room to spare, for x+y+theta*z.
    bad = set()
    for w in product(range(-8, 9), repeat=4):
        if w == (0, 0, 0, 0):
            continue
        x, y = ev(w)
        assert x or y
        if y:
            bad.add((-x * pow(y, -1, p)) % p)
    assert 1 in bad and len(bad) < p
    weight = next(j for j in range(2, p) if j not in bad)

    def point(w, q):
        x, y = ev(w)
        return (x + q * y) % p

    abstract = Counter()
    mod = Counter()
    collapsed = Counter()
    matching = {}
    for x, y, z in product(V, repeat=3):
        w = tuple(sum(row) for row in zip(x, y, tr(z)))
        f = field(w)
        r = (point(x, weight) + point(y, weight) + root * point(z, weight)) % p
        assert r == point(w, weight)
        assert matching.setdefault(f, r) == r
        abstract[f] += 1
        mod[r] += 1
        collapsed[point(w, 1)] += 1
    assert len(abstract) == len(mod)
    assert all(abstract[f] == mod[r] for f, r in matching.items())
    assert len(collapsed) < len(mod)
    return len(V) ** 3, len(bad)


def floor_quadratic(a, b):
    # floor((a+b sqrt(5))/2), including negative b
    h = isqrt(5 * b * b)
    return (a + (h if b >= 0 else -h - 1)) // 2


def bounds(R, outer):
    # In the two real embeddings of the golden ratio, the two target
    # half widths are (2+phi)R and (2-phi')R.
    def high(y):
        if not outer:
            return floor_quadratic(2 * R - y, -abs(y))
        return min(floor_quadratic(5 * R - y, R - y), floor_quadratic(3 * R - y, R + y))

    return [
        (y, -high(-y), high(y))
        for y in range(-3 * R, 3 * R + 1)
        if -high(-y) <= high(y)
    ]


def box(R, outer):
    return {(x, y) for y, lo, hi in bounds(R, outer) for x in range(lo, hi + 1)}


def lattices():
    for n in [2, 5, 9, 16, 28, 47]:
        t = 17682
        assert (t * t + 1) % P == 0 and 18 * n * n < P
        U = {(x + t * y) % P for x in range(n) for y in range(n)}
        D = (
            {(x + y) % P for x in U for y in U}
            if n <= 16
            else {(x + t * y) % P for x in range(2 * n - 1) for y in range(2 * n - 1)}
        )
        assert len(D) == (2 * n - 1) ** 2
        assert {(t * v) % P for v in U} == {(v - (n - 1)) % P for v in U}
        assert (
            len(
                {
                    (x + t * y) % P
                    for x in range(1 - n, 2 * n - 1)
                    for y in range(3 * n - 2)
                }
            )
            == (3 * n - 2) ** 2
        )
    for R in [2, 5, 12, 24, 48]:
        B = box(R, False)
        C = box(R, True)
        t = 25978
        image = {(x + t * y) % P for x, y in C}
        assert len(C) == len(image)
        if R <= 12:
            D = {(x + z, y + w) for x, y in B for z, w in B}
            E = {(x + w, y + z + w) for x, y in D for z, w in B}
            assert E <= C
            U = {(x + t * y) % P for x, y in B}
            W = {(x + y) % P for x in U for y in U}
            actual = {(x + t * z) % P for x in W for z in U}
            assert actual == {(x + t * y) % P for x, y in E} and len(E) == len(actual)
    for R in (50, 250, 1000, 5000):
        k, m = [
            sum(hi - lo + 1 for _, lo, hi in bounds(R, outer))
            for outer in [False, True]
        ]
        print("golden ratio box", R, k, m, round(m / k, 8))
    assert 94720 * k < 10000 * m < 94722 * k


def scales():
    # Ordinary basis E_1,theta E_1,E_2 + M theta E_1,theta E_2.
    # The two scales differ by a factor M. Multiplication by theta
    # has squared relation theta^2=a theta + b even with the shear.
    count = 0
    for a, b in [(0, -1), (1, 1)]:
        for M in [1, 4, 19, 2107]:

            def convert(u, v, w, z, M=M):
                return u, v + M * w, w, z

            def action(x, a=a, b=b, M=M):
                u, v, w, z = x
                return (
                    b * (v + M * w),
                    u + a * (v + M * w) - M * b * z,
                    b * z,
                    w + a * z,
                )

            lengths = (4 * M, 4 * M, 4, 4)
            for raw in product(range(-2, 3), repeat=4):
                x = (M * raw[0], M * raw[1], raw[2], raw[3])
                out = action(x)
                assert action(out) == tuple(a * h + b * j for h, j in zip(out, x))
                u, v, w, z = convert(*x)
                assert convert(*out) == (b * v, u + a * v, b * z, w + a * z)
                assert all(abs(h) <= 2 * d for h, d in zip(out, lengths))
                count += 1
    print("two-scale multiplication tests", count)


def main():
    rng = Random(7301)
    total = steps = 0
    carries()
    scales()
    for p, t, a, b in F:
        assert all(p % d for d in range(2, isqrt(p) + 1))
        assert (t * t - a * t - b) % p == 0
        for L, d, neg in product([24, 43, 68, 110], [1, 2, 3], [False, True]):
            steps += path(p, t, a, b, L, d, neg)
        for d in range(1, 5):
            total += forward(p, t, a, b, d, rng)
        checks, bad = backward(p, t, a, b, rng)
        total += checks
        print("quadratic root", p, t, "excluded weights", bad)
    for p, t in [(6_539_201, 187), (6_751_267, 189), (8_120_599, 201)]:
        total += cubic(p, t, rng)
    lattices()
    print("path points", steps, "ordered triple comparisons", total)


if __name__ == "__main__":
    main()
