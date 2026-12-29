# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Search the necessary outer block equalities up to span 256 and test every cut."""

from math import comb, factorial, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def first_possible_f():
    # For each r<=254, bound f from below if (f,f+r] contains no prime.
    N = 10**6
    flags = bytearray([1]) * (N + 1)
    for k in range(2, isqrt(N) + 1):
        if flags[k]:
            flags[k * k :: k] = bytes((N - k * k) // k + 1)
    low = [0]
    previous = 2
    for p in range(3, N + 1):
        if flags[p]:
            while len(low) < p - previous:
                low.append(previous)
            previous = p
    return low + [previous] * (255 - len(low))


def force(m, r):
    return 1 << (m - m.bit_count() - (r - 1) + (r - 1).bit_count())


def cap(m, r):
    # a+1 = n satisfies 4 n floor(log2(n)) <= 3 C / Delta.
    # Keep the largest C/Delta over all possible cuts.
    num, den = 0, 1
    for t in range(1, r):
        x = m * t // r + 1
        if m - x <= r - t:
            continue
        d = x * r - m * t
        c = t * ((m - x) * m + (r - t) * r)
        if c * den > num * d:
            num, den = c, d
    lo, hi = 1, m**3 + 2
    while lo + 1 < hi:
        n = (lo + hi) // 2
        if 4 * den * n * (n.bit_length() - 1) <= 3 * num:
            lo = n
        else:
            hi = n
    return lo - 1


def exact_f(z, m, r, a, F):
    # Direct monotone integer search in f, with (f+1)^r <= z <= (f+r)^r.
    lo = max(a + m, F)
    hi = 1 << ((z.bit_length() + r - 1) // r)
    while lo < hi:
        t = (lo + hi) // 2
        if (t + r) ** r < z:
            lo = t + 1
        elif (t + 1) ** r > z:
            hi = t
        else:
            v = comb(t + r, r) * factorial(r)
            if v < z:
                lo = t + 1
            elif v > z:
                hi = t
            else:
                return t
    # hi started at a strict upper bound, and every replacement was strict.


def run():
    bounds = first_possible_f()
    counts = [0] * 3
    hits = []
    assert bounds[34] == 9551 and bounds[85] == 155921 and bounds[254] > 999000
    for m in range(4, 257):
        for r in range(2, m - 1):
            # One subblock cannot supply a power of two >=r.
            k = 1
            while force(k + 1, 1) < r:
                k += 1
            if k < 2:
                continue
            F = max(m + 1, force(m, r) - r, bounds[r])
            if F + 1 > (m**3 + m) ** k:
                continue
            if (F + 1) ** r > (m**3 + m) ** m:
                continue
            A = cap(m, r)
            if not A or F + 1 > (A + m) ** k:
                continue
            Q = comb(F + r, r) * factorial(r)
            if comb(A + m, m) * factorial(m) < Q:
                continue
            counts[0] += 1
            z = factorial(m)
            for a in range(1, A + 1):
                z = z * (a + m) // a
                if z < Q:
                    continue
                counts[1] += 1
                f = exact_f(z, m, r, a, F)
                if f is None:
                    continue
                assert (
                    z == comb(a + m, m) * factorial(m) == comb(f + r, r) * factorial(r)
                )
                assert a >= 1 and f >= a + m
                hits.append((a, m, f, r))
                for c in range(a + 1, a + m):
                    for d in range(f + 1, f + r):
                        counts[2] += 1
                        assert factorial(a) * factorial(f + r) != factorial(
                            c
                        ) * factorial(d)
        if m % 64 == 0:
            print(
                "through",
                m,
                "surviving length pairs, searches, cuts",
                *counts,
                flush=True,
            )
    print("outer equalities", hits)
    assert exact_f(17297280, 7, 4, 7, 14) == 62
    assert hits == [(1, 5, 7, 3), (7, 7, 62, 4)]
    assert counts == [533, 216806, 26]
    print("direct split check passed")


if __name__ == "__main__":
    run()
