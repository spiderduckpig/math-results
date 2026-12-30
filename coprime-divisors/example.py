# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""A complete integer example of the two auxiliary lists in Section 3."""
from itertools import product

# Ternary levels, two copies of the four auxiliary positions, and one bit.
M = 3
K = 4
N = 2 * M + 2 * K + 1
T = (3**M - 1) // 2
L = [0, 1, 2, 3]
C = [1, 0, 0, 0]
D = -2


def subset_sums(weights):
    sums = [0]
    for w in weights:
        sums += [x + w for x in sums]
    return sums


def order(reverse_last=False):
    """Sort all subsets by one integer weight per position."""
    ternary = [b * 3**j for j in range(M) for b in (1, 2)]
    z, ones = [0] * K, [1] * K
    empty = [0] * (2 * M)
    neg = [-c for c in C]
    rows = [
        ternary + z + z + [T],
        empty + ones + z + [-1],
        empty + z + ones + [1],
        empty + L + z + [D],
        empty + z + L + [-D],
        [1] * (2 * M) + C + C + [0],
        empty + z + z + [-1],
        empty + (neg + C if reverse_last else C + neg) + [0],
        [1 << i for i in range(N)],
    ]
    weights = [0] * N
    for row in rows:
        radix = 1 + sum(map(abs, row))
        weights = [radix * a + b for a, b in zip(weights, row, strict=True)]
    assert min(weights) > 0
    sums = subset_sums(weights)
    assert len(set(sums)) == 2**N
    return {mask: i for i, mask in enumerate(sorted(range(2**N), key=sums.__getitem__))}


def canonical(s):
    """Return the subset mask for the ordinary ternary digits."""
    mask = 0
    for j in range(M):
        s, digit = divmod(s, 3)
        mask |= digit << (2 * j)
    assert s == 0
    return mask


def encode(x, u, v, bit):
    return x | (u << (2 * M)) | (v << (2 * M + K)) | (bit << (N - 1))


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    l, c = subset_sums(L), subset_sums(C)
    large = [i for i in range(2**K) if i.bit_count() == 2]
    small = [i for i in range(2**K) if i.bit_count() == 1]
    family = [(a, b) for a, b in product(large, small)
              if not a & b and l[b] - l[a] == D]
    assert family == [(0b1001, 0b0010), (0b1010, 0b0100)]
    for a, b in family:
        assert [u for u in large if (l[u], c[u]) == (l[a], c[a])] == [a]
        assert [v for v in small if l[v] == l[b]] == [b]
    assert l[0b1001] == l[0b0110] and c[0b1001] != c[0b0110]

    pos, control = order(), order(reverse_last=True)
    seen = set()
    shifted = missed = 0
    for (a, b), (aa, bb) in product(family, repeat=2):
        change = c[a] - c[b] - c[aa] + c[bb]
        for s in range(T + 1):
            x, y = canonical(s), canonical(s + T)
            if y.bit_count() - x.bit_count() != change:
                continue
            left = encode(x, a, bb, 1)
            right = encode(y, b, aa, 0)
            assert not left & right
            assert pos[right] == pos[left] + 1
            assert (left, right) not in seen
            seen.add((left, right))
            shifted += change != 0
            missed += control[right] != control[left] + 1
    assert min(shifted, missed) > 0
    print(f"{2**N} subset sums, {len(seen)} designated consecutive pairs")
    print(f"{shifted} with nonzero cardinality change")
    print(f"Reversing the last auxiliary key breaks {missed} adjacencies")


if __name__ == "__main__":
    main()
