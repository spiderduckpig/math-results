# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Increment sets and finite word tests for the quadratic triple densities."""

from collections import defaultdict
from functools import cache
from math import ceil

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

# A choice can be omitted, so each of these sets contains zero.
P, Q, U, R, T = [frozenset(x) for x in [(0, 1), (0, 2), (0, 3), (0, 3, 4), (0, 3, 5)]]
H = [P, Q, R, T]


def plus(A, B):
    return frozenset(i + j for i in A for j in B)


def odd(A):
    return any(i % 2 for i in A)


def wide(A, n):
    for first in range(n + 1):
        end = max(first + n - 1, n + 4 if n >= 16 else 0)
        if set(range(first, end + 1)) <= A:
            return True
    return n % 2 == 0 and set(range(0, n + (5 if n >= 16 else 3), 2)) <= A


@cache
def sums(n, cap):
    if n == 0:
        return {frozenset({0})}
    res = {plus(a, b) for a in sums(n - 1, cap) for b in H}
    if cap:
        res.update(plus(a, U) for a in sums(n - 1, cap - 1))
    return res


def spectra(n=18):
    layers = defaultdict(set)

    def submit(m, t, I):
        if m > n or m >= 7 and m % 2 and not odd(I):
            return
        layers[m].add((t, frozenset(I)))

    # Entry records at sizes five, six and seven.
    for choice in H:
        submit(5, 6, choice)
        submit(6, 7, choice)
        if choice != Q:
            submit(5, 4, choice)
            submit(7, 12, choice)
    submit(6, 7, {0, 3, 6})
    for z in [P, U]:
        submit(7, 10, plus(Q, z))
    # Records from a pure odd block. Its primary addition has size 1 or 3.
    ntwo = 2
    for m in range(7, n, 2):
        arity = 2 * m - 4
        for a in sums(arity - 10, 0):
            b = plus(set(range(0, ntwo * 2 + 1, 2)), a)
            for j in [1, 3]:
                submit(m + j, m * j, b)
        ntwo += arity - 10
    small = []
    numbers, counts = [], []
    for m in range(5, n + 1):
        raw = layers[m]
        L = []
        # Process smaller cross counts first. An earlier record can dominate
        # a later record only at matching availability of odd increments.
        for t, I in sorted(raw, key=lambda e: (e[0], len(e[1]))):
            if not any(J <= I and odd(I) == odd(J) for u, J in L):
                L.append((t, I))
        W = {I for t, I in L if not any(J < I for u, J in L)}
        numbers.append(len(L))
        if m <= 12:
            counts.append(len(W))
            small.extend(tuple(sorted(m + j for j in I)) for I in W)
        for I in W:
            if m >= 13:
                assert wide(I, m)
            else:
                assert (
                    any(
                        V <= I and V != {0, 3} and (m == 6 or V != {0, 3, 6})
                        for V in sums(ceil(m / 7), 2)
                    )
                    or m == 6
                    and {0, 3, 6} <= I
                )
        for t, I in L:
            if m == n:
                continue
            # A protected pair forces the even step with only even options.
            if m % 2 == 0 and not odd(I):
                num = max(0, t - (4 if m == 6 else 6))
                submit(m + 2, 2 * m, plus(I, range(0, 2 * num + 1, 2)))
            # Ordinary steps retain these independent new choices. A hard
            # three-merge outside size six also supplies an extra atom option.
            count = min(3, t - 3) if m == 6 else max(t - 5, 0)
            for A in sums(count, 3 if m == 6 else 1):
                if m == 6 and I == {0, 3, 6} and not any(a % 3 for a in A):
                    continue
                V = plus(I, A)
                for j in [1, 2, 3]:
                    if m % 2 == 0 and j % 2 and not odd(V):
                        continue
                    if j == 3 and m != 6:
                        for bonus in [P, Q]:
                            submit(m + j, m * j, plus(V, bonus))
                    else:
                        submit(m + j, m * j, V)
    print("undominated records", numbers)
    print("letters by size", counts)
    assert numbers == [4, 6, 10, 19, 18, 19, 17, 21, 17, 21, 17, 21, 17, 21]
    assert counts == [4, 5, 3, 7, 7, 5, 6, 7]
    return sorted(small)


def filter_word(A, k):
    """Bit i encodes a possible total i from one of two adjacent starts."""
    below = (1 << k) - 1
    sizes = [len(A)]
    while A:
        # ok(x) means some continuation lets all totals in x pass k without hitting it.
        @cache
        def ok(x, alphabet=A):
            if not x:
                return True
            for a in alphabet:
                t = 0
                for j in a:
                    t |= x << j
                if t >> k & 1:
                    continue
                if ok(t & below):
                    return True
            return False

        def start(a):
            t = 1
            for j in a:
                t |= 1 << j
            return not t >> k & 1 and ok(t & below)

        B = [a for a in A if start(a)]
        sizes.append(len(B))
        ok.cache_clear()
        if B == A:
            break
        A = B
    return sizes


def verify(alphabet, cases):
    for k, expect in cases.items():
        values = filter_word(alphabet, k)
        print("k =", k, values, flush=True)
        assert values == expect


if __name__ == "__main__":
    ordinary = [[3, 4], [3, 5], [4, 5], [4, 6], [5, 6], [6, 7, 8], [7, 8, 9, 10, 11]]
    six = [
        [3, 4],
        [3, 5],
        [4, 5],
        [4, 6],
        [4, 7],
        [5, 6],
        [6, 7, 8],
        [6, 7, 9, 10],
        [6, 8, 9, 11],
        [6, 8, 10],
        [7, 8, 9, 10, 11],
    ]
    verify(ordinary, {16: [7, 4, 1, 0], 18: [7, 4, 1, 0], 20: [7, 2, 0]})
    verify(six, {18: [11, 6, 3, 0], 24: [11, 3, 0], 30: [11, 2, 0], 36: [11, 2, 0]})
    verify(
        spectra(),
        {36: [44, 16, 15, 8, 4, 0], 48: [44, 5, 0], 60: [44, 5, 0], 72: [44, 5, 0]},
    )
    # Controls. Neither of these alphabets can be eliminated by the test.
    assert filter_word([(6, 8), (7, 9, 11, 13)], 36) == [2, 2]
    assert filter_word([(7, 9, 11)], 24) == [1, 1]
    print("all finite spectra and word tests passed")
