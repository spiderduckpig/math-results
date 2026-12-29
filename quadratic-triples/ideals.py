# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Count diamonds by recurrence and compare to explicit constructions through h = 6."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def g(t):
    return 2 * t * t - t + 1


def ext(a, n, disabled=0):
    # down[t] counts downward-closed supersets, one[t] those with one new maximum.
    down = [0] * (n + 1)
    one = [0] * (n + 1)
    down[a] = 1
    for t in range(a + 1, n + 1):
        for i in range(a, t):
            j = t - i
            e = (-1) ** (j - 1) * down[i] * comb(g(i) - disabled, j)
            down[t] += e
            one[t] += j * e
    return sum(one)


def B(h):
    return 1 + ext(1, h)


def loss(h, t):
    return 1 + ext(t + 1, h) - ext(t, h - 1, 1)


def audit(h=6):
    # Start with the triple on 0,1,2 and diamond on 0,1 with core 3,4.
    dep = [frozenset()] * 3 + [frozenset([0])] * 2
    slots = [(0, 1)]
    reserved = set(combinations(range(3), 2)) | set(combinations([0, 1, 3, 4], 2))
    new = 0
    while new < len(dep):
        # When vertex v first arrives, pair it with older vertices only.
        v = new
        new += 1
        if len(dep[v]) == h:
            continue
        for w in range(v):
            if (w, v) in reserved:
                continue
            old = dep[v] | dep[w]
            if len(old) >= h:
                continue
            n = len(dep)
            i = len(slots)
            slots.append((w, v))
            dep.extend([old | {i}] * 2)
            reserved.update(combinations((w, v, n, n + 1), 2))
    ideals = dep[3::2]
    print("principal size distribution", sorted(Counter(map(len, ideals)).items()))
    assert len(ideals) == B(h)
    cnt = Counter(j for F in ideals for j in F)
    for j, F in enumerate(ideals):
        if not j:
            continue
        t = len(F) - 1
        assert cnt[j] == loss(h, t)
        assert cnt[j] <= 1 + ext(t + 1, h)
    print(
        "actual loss and upper estimate",
        [(t, loss(h, t), 1 + ext(t + 1, h)) for t in range(1, h)],
    )
    print("L =", 2 * len(ideals) + 1, "J =", 3 * (2 * len(ideals) + 1) - 1)


def density(k):
    if k < 8 or k % 2:
        raise ValueError("Expected an even integer k at least eight")
    if k % 3:
        return Fraction(3, 16)
    if k % 4:
        return Fraction(2, 11)
    total = 2 * B(k // 4) + 1
    return Fraction(total, 6 * total - 2)


if __name__ == "__main__":
    for h in range(3, 7):
        audit(h)
    assert [1 + ext(t + 1, 6) for t in range(2, 6)] == [4753, 552, 47, 1]
    assert density(12) == Fraction(31, 184)
    assert density(24) == Fraction(83431, 500584)
    assert density(36) == Fraction(2756303719, 16537822312)
    for k in range(8, 49, 2):
        print(k, density(k))
