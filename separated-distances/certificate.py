# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""Rational certificate for sections 8 and 9 of the paper on separated distances.

The synthetic tests exercise the residue assignment in sections 2 to 4.
They neither generate the full configuration nor verify the asymptotic argument."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import pairwise
from math import ceil, factorial, floor
from random import Random

R, P, w, phi = map(F, [".49597541", ".33548756", "2.475184", "-.9644666"])
h = F(1, 2)


def trig(x, offset):
    assert abs(x) < 1
    y = sum(
        (-1) ** ((j - offset) // 2) * x**j / factorial(j) for j in range(offset, 19, 2)
    )
    err = F(1, factorial(19))
    assert y - err > -1 and y + err < 1
    return y - err, y + err


def sine(v):
    return trig(phi + w * v, 1)


def bounds(z):
    return 2 * R**2 + P**2 + 2 * R * P * z


def test_slope(v, above):
    for z in sine(v):
        y = 4 * (R * P * w) ** 2 * (1 - z * z) - bounds(z)
        assert y > 0 if above else y < 0
    # Check the sign on the entire rational enclosure, including the vertex.
    l, u = sine(v)
    r = 4 * (R * P * w) ** 2
    if above:
        assert r * (1 - max(l * l, u * u)) > bounds(u)
    else:
        assert l * u > 0 and r * (1 - min(l * l, u * u)) < bounds(l)


def Dbound(v, lower, upper):
    a, b = sine(v)
    assert F(lower) ** 2 < bounds(a) <= bounds(b) < F(upper) ** 2


def verify():
    assert -1 < phi < phi + w * h < 1 and w / 4 < 1
    assert R * w * trig(w / 4, 0)[0] > F("1.000000019")
    assert 2 * R * trig(w / 4, 1)[1] < F(".575385865")
    Dbound(0, ".575385877", ".575385879")
    Dbound(h, ".833247796", ".833247798")
    a, b, c, d = map(F, [".10030517", ".10030518", ".45704886", ".45704887"])
    for v, flag in [(a, False), (b, True), (c, True), (d, False)]:
        test_slope(v, flag)
    Dbound(a, ".621332816", ".621332819")
    Dbound(d, ".812275439", ".812275441")
    nu = (
        h
        + (c - b)
        + 2 * (F(".621332816") - F(".575385879") + F(".833247796") - F(".812275441"))
    )
    assert nu > F(".99058225")
    assert F(".833247798") / nu**2 < F(".849167")
    assert F(".849167") * F(27, 23) < F(".997")
    print("Rational checks passed.")
    print("Retained fraction greater than", nu)
    print(
        "Diameter coefficient bounded above by", F(".833247798") / nu**2, "< 0.849167"
    )


def witnesses():
    # Exact finite tests of the label logic. Inputs are synthetic.
    # A row starts at z_j + a multiple of Q, and its type is (lane, fraction).
    # Targets are packed in disjoint intervals of width W.
    rng = Random(670)
    nobs = near = broken = hidden = bad = 0
    for run in range(160):
        lanes = 2 + run % 7
        copies = 2 + run % 5
        W = 10000
        counts = [rng.randrange(1, 5) for _ in range(3)]
        C = sum(counts)
        Q = lanes * C
        xs = []
        for b, slots in enumerate(counts):
            # Several ranks in some of the same quotient bands, including negative ones.
            d = F(Q, slots)
            t = F(b * W - 15000) + F(rng.randrange(8), 7)
            while t < b * W - 5000:
                xs.append((b, t))
                t += d + F(rng.randrange(12), 17) + rng.randrange(0, 25) * Q
        used = Counter()
        labels = []
        for b, t in xs:
            q = floor(t / Q)
            r = sum(counts[:b]) + used[b, q]
            used[b, q] += 1
            assert used[b, q] <= counts[b]
            u = q * Q + r
            assert abs(t - u) <= Q
            labels.append((b, t, u))
        assert len({u for b, t, u in labels}) == len(labels)
        good = set()
        stripped = set()
        samefrac = set()
        broken_here = False
        hidden_here = False
        for j in range(2 * lanes * copies + 2):
            lane = (j // copies) % lanes
            frac = j % copies
            r = lane * C
            base = (j // (lanes * copies)) * Q * ceil((W + 4 * Q) / Q)
            for b, t, u in labels:
                x = (base + r + u) * copies + frac
                assert x not in good
                good.add(x)
                plain = (base + u) * copies + frac
                hidden_here |= plain in stripped
                stripped.add(plain)
                alt = (base + r + u) * copies
                broken_here |= alt in samefrac
                samefrac.add(alt)
            if j == 0:
                # An early return to type (0,0) shifts by a small nonzero multiple
                # of Q. Choose it from two different members of one residue class.
                residues = defaultdict(list)
                for b, t, u in labels:
                    residues[b, u % Q].append(u)
                seq = next(
                    (sorted(vals) for vals in residues.values() if len(vals) > 1), None
                )
                assert seq is not None
                step = seq[1] - seq[0]
                assert step % Q == 0 and 0 < step <= W + 2 * Q
                shifted = {(u + step) * copies for b, t, u in labels}
                bad += int(not shifted.isdisjoint(good))
        x = sorted(good)
        assert all(a < b for a, b in pairwise(x))
        near += sum(b - a == 1 for a, b in pairwise(x))
        nobs += len(x)
        broken += int(broken_here)
        hidden += int(hidden_here)
    assert broken == hidden == bad == 160 and near > 10000
    print(
        "labels",
        nobs,
        "minimum spacings attained",
        near,
        "collisions when each condition is omitted",
        broken,
        hidden,
        bad,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    verify()
    witnesses()
