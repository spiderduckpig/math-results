# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Construct the coloring and the larger one-color set on [34]^4.

Bits in a matrix are in row-major order. The four coordinates are numbered
from 0 in the code, from 1 in the paper. No saved search output is required.
"""

from itertools import combinations, product

N = 34
PAIRS = tuple(combinations(range(N), 2))
FULL = (1 << (N * N)) - 1


def mul(x, y):
    # GF(8) in the basis 1, a, a^2 with a^3 = a+1.
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        if x & 8:
            x ^= 0b1011
        y >>= 1
    return z


def trace(z):
    z2 = mul(z, z)
    return z ^ z2 ^ mul(z2, z2)


H = [0] + [next(y for y in range(1, 8) if mul(x, y) == 1) for x in range(1, 8)]
DOT = [[trace(mul(x, y)) for y in range(8)] for x in range(8)]
assert {x for row in DOT for x in row} == {0, 1}
assert [DOT[1][H[x]] for x in range(8)] == [0, 1, 1, 0, 1, 0, 1, 0]


def ordinary_pair(x, y):
    u, v = x % 8, y % 8
    w, z = (x >> 3) & 1, (y >> 3) & 1
    a = H[u ^ v]
    return a, DOT[u][a] ^ w ^ z, (w & z) ^ ((x ^ y) >> 4)


OLD = [[ordinary_pair(x, y) for y in range(32)] for x in range(32)]
EXTRA_WORDS = {0b0001, 0b0010, 0b0111, 0b1000, 0b1101, 0b1110}


def paint(x):
    """Return the color and membership in the separate larger set."""
    new = [i for i in range(4) if x[i] >= 32]
    if not new:
        a, b, c = OLD[x[0]][x[1]]
        d, e, f = OLD[x[2]][x[3]]
        color = DOT[a][d] ^ (b & e) ^ c ^ f
    elif len(new) == 1:
        i = new[0]
        j = (i + 1) % 4
        a, b = (x[r] for r in range(4) if r not in (i, j))
        color = (
            (x[i] - 32)
            ^ (((x[j] ^ a ^ b) >> 3) & 1)
            ^ DOT[(x[j] ^ a) % 8][H[(a ^ b) % 8]]
        )
    elif len(new) == 2:
        a, b = (z % 8 for z in x if z < 32)
        i, j = new
        color = x[i] ^ x[j] ^ DOT[1][H[a ^ b]]
    elif len(new) == 3:
        i = 6 - sum(new)
        a, b, c = (x[j] - 32 for j in new)
        majority = (a + (b ^ (i == 2)) + c) >= 2
        color = ((x[i] >> 3) & 1) ^ (i in (0, 3)) ^ majority
        condition = (b == c, a != b, b != c, a == b)[i]
        return color, (color == 0 or (x[i] % 8 < 2 and condition))
    else:
        a, b, c, d = (v - 32 for v in x)
        return a ^ b, 8 * a + 4 * b + 2 * c + d in EXTRA_WORDS
    return color, color == 0


def build():
    # The last two axes are packed into one integer at each (i,j).
    one = [[0] * N for _ in range(N)]
    enlarged = [[0] * N for _ in range(N)]
    for x in product(range(N), repeat=4):
        i, j, k, l = x
        bit = 1 << (N * k + l)
        c, in_set = paint(x)
        assert c in (0, 1)
        if c:
            one[i][j] |= bit
        if in_set:
            enlarged[i][j] |= bit
    zero = [[FULL ^ mask for mask in row] for row in one]
    return zero, one, enlarged


def no_rectangle(mask, n):
    # seen[j] records larger columns already seen alongside column j.
    seen = [0] * n
    line = (1 << n) - 1
    while mask:
        row = mask & line
        mask >>= n
        while row & (row - 1):
            first = row & -row
            row ^= first
            j = first.bit_length() - 1
            if seen[j] & row:
                return False
            seen[j] |= row
    return True


def verify(matrix, size):
    assert sum(mask.bit_count() for row in matrix for mask in row) == size
    count = 0
    for a, b in PAIRS:
        links = [matrix[a][i] & matrix[b][i] for i in range(N)]
        for c, d in PAIRS:
            if not no_rectangle(links[c] & links[d], N):
                raise AssertionError(("box over coordinate pairs", a, b, c, d))
            count += 1
    assert count == 314721
    print(f"{size:,} cells, {count:,} intersections, no box")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    # Each of the 512 masks on a 3 by 3 grid has an independent direct test.
    pairs3 = list(combinations(range(3), 2))
    for m in range(512):
        contains = any(
            all(m & (1 << (3 * i + j)) for i, j in product(rows, cols))
            for rows, cols in product(pairs3, repeat=2)
        )
        assert no_rectangle(m, 3) != contains
    zero, one, enlarged = build()
    assert all((a ^ b) == FULL for x, y in zip(zero, one) for a, b in zip(x, y))
    assert 668168 * 2 == N**4
    verify(zero, 668168)
    verify(one, 668168)
    verify(enlarged, 668230)
