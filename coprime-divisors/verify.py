# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Rational certificate for the bounds on coprime consecutive divisors.

Run with uv run verify.py. No numerical solver or floating-point operation
is used. All data except the tangent points and the interval endpoints
are generated here from the parameters in the paper.
"""
from fractions import Fraction as Q
from functools import cache
from math import isqrt
from pathlib import Path

P = Q(4, 5)
R = 2 * P
Z, Y = Q("0.55922"), Q("0.2207282")
A = Z * (1 - Z) * (1 - Y)
THETA = (1 - Z) / Z
K = THETA * Y / (1 - Y)
BASE = Q("1.835996")
UNIT = 10**15
MICRO = 10**6
DATA = Path(__file__).with_name("planes.txt")

# Each row gives the integer coefficient, the function and its parameters.
# T(i,d) has its corner at i/64. A(b) uses b/100 in the paper's notation.
TERMS = (
    (304092191, "X"),
    (9679370117, "C"),
    (17663629, "B"),
    (25114188, "T", 1, 6),
    (39119303, "T", 2, 6),
    (70646814, "T", 3, 8),
    (57574892, "T", 4, 10),
    (103149183, "T", 5, 12),
    (75645805, "T", 6, 14),
    (123206904, "T", 7, 14),
    (78169547, "T", 8, 14),
    (130276926, "T", 9, 14),
    (73703555, "T", 10, 14),
    (64543398, "T", 11, 14),
    (154976828, "T", 12, 12),
    (9270960, "T", 13, 12),
    (593502527, "T", 18, 8),
    (152070837, "T", 24, 6),
    (546399867, "T", 48, 3),
    (399579979, "T", 60, 2),
    (71187162, "A", 19),
    (198363215, "A", 20),
)
WEIGHTS = [Q("1.0000017") * term[0] / 10**10 for term in TERMS]
EPS = Q(1, UNIT)


def floor_units(x):
    return x.numerator * UNIT // x.denominator


def ceil_units(x):
    return -floor_units(-x)


@cache
def sqrt_lo(x):
    assert x >= 0
    return Q(isqrt(x.numerator * UNIT**2 // x.denominator), UNIT)


def fifth_lo(x):
    """Round x^(1/5) down to a multiple of 1/UNIT by integer Newton steps."""
    assert x >= 0
    n = x.numerator * UNIT**5 // x.denominator
    if not n:
        return Q(0)
    a = 1 << ((n.bit_length() + 4) // 5)
    while True:
        b = (4 * a + n // a**4) // 5
        if b >= a:
            assert a**5 <= n < (a + 1)**5
            return Q(a, UNIT)
        a = b


@cache
def power_lo(x):
    return fifth_lo(x**4)


@cache
def inverse_lo(x):
    return fifth_lo((1 / x)**8)


def mesh(exponent):
    knots = {Q(i**exponent, 2 * 460**exponent) for i in range(461)}
    return sorted(knots | {1 - u for u in knots} | {Q(i, 64) for i in range(65)})


def squared(term, u):
    """Exact G(u)^2, except for A, where this is a lower bound."""
    _, kind, *args = term
    if kind == "X":
        return 1 - u
    if kind == "C":
        return Q(1)
    if kind == "B":
        return Q(3, 100) * (1 - u) + u
    if kind == "T":
        i, d = args
        assert 0 < i < 64 and d > 0
        v = Q(i, 64)
        return u + min(u / v, (1 - u) / (1 - v)) / d
    assert kind == "A" and 0 <= args[0] <= 100
    b = Q(args[0], 100)
    return max(Q(0), sqrt_lo(u) + b * (sqrt_lo(1 - u) - 1))**2


def input_rows():
    knots = mesh(3)
    err = dict.fromkeys(knots, Q(0))
    for l, h in zip(knots, knots[1:]):
        if l == 0:
            e = Q(256, 3125) * (power_lo(h) + EPS)
        else:
            e = (h - l)**2 * P * (1 - P) * (power_lo(l) + EPS) / (8 * l**2)
        err[l] = max(err[l], e)
        err[h] = max(err[h], e)
    upper = {v: power_lo(v) + EPS + err[v] for v in knots}
    theta_p = power_lo(THETA) + EPS
    rows = []
    for v in knots:
        c = [Q(floor_units(w * power_lo(squared(term, v))), UNIT)
             for term, w in zip(TERMS, WEIGHTS)]
        rows.append((upper[1 - v], theta_p * upper[v], c))
    return rows


def law_rows():
    knots = mesh(2)
    errors = {u: [Q(0)] * len(TERMS) for u in knots}
    for l, h in zip(knots, knots[1:]):
        # q^2 runs from a to b, where q is the interpolation parameter.
        left, right = (l, h) if h <= Q(1, 2) else (h, l)
        a, b = (l, h) if left == l else (1 - h, 1 - l)
        assert 0 <= a < b <= Q(1, 2)
        step2 = (sqrt_lo(b) + EPS - sqrt_lo(a))**2
        for j, term in enumerate(TERMS):
            if term[1] == "A":
                curvature = Q(3)
            else:
                g0 = squared(term, left)
                g1 = squared(term, right)
                slope = (g1 - g0) / (b - a)
                intercept = g0 - slope * a
                assert intercept >= 0
                curvature = Q(0)
                if slope < 0:
                    assert sqrt_lo(g1) > 0
                    curvature = -slope * intercept / sqrt_lo(g1)**3
            e = step2 * curvature / 8
            errors[l][j] = max(errors[l][j], e)
            errors[h][j] = max(errors[h][j], e)
    rows = []
    for u in knots:
        s = floor_units(sqrt_lo(u) + K * sqrt_lo(1 - u))
        g = [ceil_units(sqrt_lo(squared(term, u)) + 4 * EPS + e)
             for term, e in zip(TERMS, errors[u])]
        rows.append((s, g))
    return rows


def planes(path=DATA):
    """Check tangent minorants against secant majorants on a full partition."""
    inputs, grid = input_rows(), law_rows()
    assert len(inputs) == 981 and len(grid) == 977
    lo, hi = 223258, 1024620
    assert all(lo * UNIT <= s * MICRO <= hi * UNIT for s, _ in grid)
    row, edge, count, margin = 0, lo, 0, None
    with path.open(encoding="ascii") as data:
        for line in data:
            idx, start, end, *ds = line.split()
            i, l, h = int(idx), int(start), int(end)
            assert (i, l) == (row, edge) and l < h <= hi
            edge = h
            if h == hi:
                row += 1
                edge = lo
            x, y = Q(l, MICRO), Q(h, MICRO)
            a, b, c = inputs[i]
            d = list(map(Q, ds))
            assert len(d) == len(c) and min(d) > 0
            slope = b * (inverse_lo(x) - inverse_lo(y)) / (y - x)
            assert slope >= 0
            alpha = a + b * (inverse_lo(x) + EPS) + slope * x
            t = [inverse_lo(v) for v in d]
            constant = (1 + R) * sum(w * v for w, v in zip(c, t))
            # Divide the integer difference below by UNIT^2 to recover
            # a lower bound on the left minus the right of the plane test.
            offset = floor_units(constant - alpha) * UNIT
            beta = floor_units(slope)
            coeff = [ceil_units(R * w * (v + EPS) / z)
                     for w, v, z in zip(c, t, d)]
            worst = min(offset + beta * s - sum(a * b for a, b in zip(coeff, g))
                        for s, g in grid)
            assert worst > 0, (i, l, h, worst)
            margin = worst if margin is None else min(margin, worst)
            count += 1
    assert (row, edge, count) == (len(inputs), lo, 7880)
    print(f"{len(inputs)} input knots, {len(grid)} law knots, {count} intervals")
    print(f"{count * len(grid)} inequalities, minimum margin >",
          f"{(margin * 10**12 - 1) // UNIT**2}/10^12")


def ln_bounds(x):
    """Rational bounds by the atanh series, with a geometric tail."""
    assert 0 < x <= 2
    if x < 1:
        # log x = log(2x) - log 2 until the argument belongs to [1,2].
        a, b = ln_bounds(2 * x)
        c, d = ln_bounds(Q(2))
        return a - d, b - c
    v = (x - 1) / (x + 1)
    m = 22
    s = 2 * sum(v**j / j for j in range(1, 2 * m, 2))
    return s, s + 2 * v**(2 * m + 1) / ((2 * m + 1) * (1 - v**2))


def entropy_bound():
    p, q = Q("0.4719039931591641"), Q("0.0442790508519992")
    t = Q(1, 2) - Q("0.278395358836")
    assert 0 < q < p < 1 - q and 0 < t < Q(1, 2)

    def entropy(parts, upper):
        return -sum(x * ln_bounds(x)[0 if upper else 1] for x in parts)

    gain = (entropy([p, q, 1 - p - q], False)
            - t * entropy([p, 1 - p], True)
            - (1 - t) * entropy([q, 1 - q], True)
            - (ln_bounds(Q(2))[1] + ln_bounds(Q(3, 2))[1]) / 2)
    assert gain > Q(5, 10**13)
    print("Lower bound: entropy margin > 5/10^13 in natural units")


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    entropy_bound()
    mass = sum(WEIGHTS)
    assert min(WEIGHTS) > 0 and 0 < K < 1 and 0 < THETA < 1
    assert mass == Q(129676498719673059, 10**17)
    assert Q("1.8359959142")**13 * A**4 < mass**5 < Q("1.8359959143")**13 * A**4
    assert Q("1.8359959143") < BASE
    assert 4**8 < (2 * Q("1.174"))**13
    assert all(2**n < Q("1.174") * n * Q("1.83599")**n for n in range(1, 32))
    # At the length-class cutoff for n=32, the increasing function
    # (1+log n) log 7 - log(36 n (1+log n) + 3/2) is positive.
    l2, u2 = ln_bounds(Q(2))
    l7 = ln_bounds(Q(7, 4))[0] + 2 * l2
    assert 36 * 32 * (1 + 5 * u2) + Q(3, 2) < Q(13, 10) * 2**12
    assert (1 + 5 * l2) * l7 > 12 * u2 + ln_bounds(Q(13, 10))[1]
    assert l7 > 1 + 1 / (1 + 5 * l2)
    print("Total coefficient", mass)
    planes()
    print("Upper bound: (M^5/a^4)^(1/13) <", BASE)


if __name__ == "__main__":
    main()
