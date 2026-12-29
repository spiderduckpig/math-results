# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Fixed-point enclosure certificate for the estimates for long spans.
All comparisons use integers. No floating point or third-party dependencies.
"""

from fractions import Fraction
from functools import lru_cache
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

B = 10**105


def up(n, d):
    assert d > 0
    return -((-n) // d)


class I:
    __slots__ = ("hi", "lo")

    def __init__(self, n, h=None):
        if h is not None:
            assert isinstance(n, int) and isinstance(h, int) and n <= h
            self.lo, self.hi = n, h
        elif isinstance(n, I):
            self.lo, self.hi = n.lo, n.hi
        elif isinstance(n, int):
            self.lo = self.hi = n * B
        else:
            assert isinstance(n, str)
            v = Fraction(n) * B
            self.lo = v.numerator // v.denominator
            self.hi = up(v.numerator, v.denominator)

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, o):
        o = I(o)
        return I(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __sub__(self, o):
        return self + (-I(o))

    def __rsub__(self, o):
        return I(o) + (-self)

    def __mul__(self, o):
        o = I(o)
        t = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return I(min(t) // B, up(max(t), B))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = I(o)
        assert o.lo > 0
        return self * I(B * B // o.hi, up(B * B, o.lo))

    def __rtruediv__(self, o):
        return I(o) / self

    def __pow__(self, h):
        assert isinstance(h, int) and h >= 0
        return I(1) if h == 0 else self * (self ** (h - 1))

    def __lt__(self, o):
        return self.hi < I(o).lo

    def __gt__(self, o):
        return self.lo > I(o).hi

    def fmt(self, upper=True):
        v = up(self.hi * 1000, B) if upper else self.lo * 1000 // B
        return (
            ("-" if v < 0 else "")
            + str(abs(v) // 1000)
            + "."
            + str(abs(v) % 1000).zfill(3)
        )

    def small(self):
        assert self.hi - self.lo < B // 10**12, (self.lo, self.hi)
        return self


def sqrt(x):
    x = I(x)
    return I(isqrt(B * x.lo), 1 + isqrt(B * x.hi))


def exp(x):
    x = I(x)
    if x.hi < 0:
        return 1 / exp(-x)
    assert x.lo >= 0
    k = 0
    while x.hi > B // 2:
        x = x / 2
        k += 1
    t = s = I(1)
    for j in range(1, 66):
        t = t * x / j
        s = s + t
    # At x<=1/2 the sum of the omitted terms is below the last term.
    y = I(s.lo, s.hi + t.hi)
    for _ in range(k):
        y = y * y
    return y


def log1(x):
    assert x.lo >= B and x.hi <= 2 * B
    t = (x - 1) / (x + 1)
    z = t * t
    term = t
    f = I(0)
    for i in range(100):
        f = f + term / (2 * i + 1)
        term = term * z
    # log x = 2 atanh(t), t<=1/3
    return I(2 * f.lo, 2 * f.hi + 3 * term.hi)


LN2 = log1(I(2))


@lru_cache(None)
def point_log(n):
    assert n >= B
    k = n.bit_length() - B.bit_length()
    if n < (B << k):
        k -= 1
    z = I(n // (1 << k), up(n, 1 << k))
    return k * LN2 + log1(z)


def log(x):
    x = I(x)
    return I(point_log(x.lo).lo, point_log(x.hi).hi)


def sinc_lower(x, H):
    # pi < 355/113. sinc is decreasing up to pi/2 and beyond.
    # Return the odd truncation, a strict underestimate.
    assert 2 <= H <= x
    a = I(355) * H / (226 * x)
    assert a < I("1.571")
    s = sum((-1) ** j * a ** (2 * j) / factorial(2 * j + 1) for j in range(6))
    assert s > I(".636")
    return s


@lru_cache(None)
def moments(H):
    # Exact integer convolution of the triangular coefficients.
    cnt = [0] * (2 * H)
    for h in range(1 - H, H):
        for k in range(1 - H, H):
            cnt[abs(h + k)] += (H - abs(h)) * (H - abs(k))
    assert sum(cnt) == H**4
    P = sum(cnt[j] * sqrt(j) for j in range(1, 2 * H)) / H**4
    J = sum(cnt[j] / sqrt(j) for j in range(1, 2 * H)) / H**4
    D = sum(2 * (H - j) ** 2 / sqrt(j) for j in range(1, H)) / H**4
    return P, J, D


L0 = I("42.8")
C = I("3.99")
Z0 = I("1.002")
Q0 = I(".998")


def prerequisites():
    L = L0
    b = exp(L)
    M = (L + log(C * L)) / 3
    m = exp(M)
    # Rosser-Schoenfeld and an upper endpoint strictly below 4*10^18
    assert I(".0242269") / log(10**8) < I(".002")
    assert b * Z0 < Q0 * (4 * 10**18)
    assert 257 * 7 > 220 * 8 and 5 * 10**8 > 790**3 and 790 * 7 > 540 * 8
    assert 5 * 10**12 > 10000**3 and 10000 * 7 > 1476 * 8
    # Initial parameter bounds
    assert L / LN2 + log(6 * L + 2) / LN2 - 1 < 2 * L
    assert L / LN2 + log(2 * L + 2) / LN2 - 1 < I("1.58") * L
    assert 8 * I("1.58") * L**2 / (7 * exp((L + log(5)) / 3)) < I(".0013")
    assert sqrt(I("1.58") * 8 / 7) * L / sqrt(b) < I(".000001")
    assert 4 * Q0 * (L - log(1 / Q0)) > C * L
    assert m > 8500000 and I("1.58") * L / m < I(".00009")
    assert 2 * I(".999") * (L - log(1 / Q0)) > I("1.99") * L
    assert I("1.0001") * I("1.58") / Q0 < I("1.6")
    assert I("1.6") / C < I(".402")
    # Prime weight
    assert Z0 * (exp(L / 3) + exp(L / 4) + L / LN2 * exp(L / 5)) / m < I(".226")
    assert I(".226") + I(".002") + (1 + L + (I(".402") * L + 1) * L) / m + log(
        1 / Q0
    ) < I(".25")
    assert exp((I("4.004") + I("1.252")) / 2) * I(".06") < 1
    assert (I("1.6") / I(".06")) ** 2 < exp(I("6.6"))
    assert (L + 4 * log(L) + I("6.6")) / 3 < I(".505") * L
    assert I(".06") * exp(I(".495") * L / 2) > 2000
    # Constants for the large divisors
    assert I("1.99") * L > 85 and I("1.6") * L**2 < 2940
    l = I(".0005")
    assert (2 + I(".0014")) / (1 - l * l) < I("2.01")
    assert (1 + l) / Q0 / 2 < I(".502")
    assert (1 / (1 - l) ** 2 - 1) / l < I("2.01")
    assert 1 / (1 - l) + I("2.01") * I("1.001") / sqrt(300 * 85) < I("1.02")
    assert I("1.02") * I("1.0005") < I("1.021")
    assert (I("1.005") * (1 + I(1) / 85) + I("1.01")) * I("1.001") < I("2.05")
    assert 4 + 4 * I("1.001") / (1 - I("1.021") / 300) < I("8.15")
    assert 4 * I("1.021") / (1 - I("1.021") / 300) < I("4.25")
    assert I("1.005") * I("1.004") < I("1.01")
    assert I(".0013") / Q0 < I(".0014")
    print("initial inequalities passed")


def checks():
    T = I("55.8")
    z = exp(L0)
    b = exp(T)
    m = exp((T + log(C * T)) / 3)
    assert C * T > 0
    assert m / (b / z + 1) > 1630
    assert I(".999") * 1630 / I("1.08") > 1476
    assert I("2.16") * sqrt(I("1.58") * 8 / 7) * T * sqrt(b) / z < I(".00006")
    assert I(".08") * I(".95") - I(".0013") > I(".07")
    assert I("1.01") * I(".00006") < I(".01")
    # Constants after the derivative estimate
    for r, t in [(I("1.1"), I("2.28")), (I(2), I("2.4"))]:
        assert sqrt(2 / I("3.14")) * (1 + sqrt(r)) * sqrt((1 + r) / r) < t
    assert 3 / sqrt(I("3.14")) < I("1.7")
    for v, j in [(63, 6), (95, I("6.4")), (200, I("7.1"))]:
        assert log(v) + (I("6.6") - log(C)) / 3 < j
    print("scaled interval and elementary derivative checks passed")


def unbounded():
    L = I(200)
    Y = I("3.2") * L
    F = (I(355) / (226 * sqrt(2))) ** 4
    assert (L + 4 * log(L) + I("6.6")) / 3 < I(".39") * L
    assert I(".39") + log(Y) / L < I(".43")
    assert I(".8") * L * I("1.6") * L**2 / exp(L / 3) < I(".001")
    assert F / (2 * I(".44") ** 2) < I("3.96")
    assert F * 2 * sqrt(2 * I("1.001") / C) * (1 - 1 / sqrt(2)) * I(".76") / sqrt(
        2
    ) < I(".35")
    E = 3 / exp(L / 3) + 20 / (C * L**2)
    Q = I("1.7") * Y * sqrt(Y) * sqrt(1 / exp(I(".61") * L) / (2 * I(".997")))
    inv = 1 / (I(".06") * exp(I(".305") * L))
    V = I("4.8") * sqrt(2 * I(".402") * L / exp(L / 3)) + I("1.7") * Y * sqrt(Y) * sqrt(
        Z0 * inv / 2
    )
    assert F * (E + Q + V) < I(".001")
    N = I("3.96") * 10 / L * 31 / 16 + I("4.2") / sqrt(L) + I(".005")
    assert N < I(".69")
    W = I("1.6") * L**2
    assert I("1.001") * I(".402") / I("3.2") < I(".126")
    assert I("8.15") / sqrt(Y * I(".99") * L) < I(".027")
    assert I("4.25") / Y * (I(".75") + log(sqrt(Y * W) / 2) / 2) < I(".04")
    assert I("2.05") / Y + W * (I("1.6") + I(".51") * log(W)) / exp(L / 3) < I(".004")
    assert I(".69") * I(".43") + I(".197") < 1 - I(".39") - I(".25") / L - Z0 / 10
    print("elementary unbounded range passed")


def row(u, v, i, j, minimum):
    print(u, v, i, j, end=" ")
    u, v, i, j = map(I, (u, v, i, j))
    d = (u + log(C * u)) / 3
    m = exp(d + i)
    V = d + j
    G = exp(V - u)
    T = 1 / (C * u * exp(3 * i))
    A = I(".99") * u
    B = I("1.6") * v**2
    S = I("1.6") * v / (C * exp(3 * i))
    delta = I("1.6") * u**2 / m
    inv = exp(2 * V - u) / (Q0 * A)
    alt = sqrt(G) / I(".06")
    inv = min(inv, alt)
    budget = u - V - I(".25") - 10 * Z0
    R = 480
    cost = I(0)
    x = 10
    n = 0
    while x < R:
        y = min(R, x + x // 10)
        H = 2
        while (2 * H + 1) ** 4 < 16 * x**3:
            H += 1
        assert (2 * H - 1) ** 4 <= 16 * x**3 <= (2 * H + 1) ** 4
        assert 10 * y <= 11 * x and H <= x and H * delta < I(".1") and m > H
        F = 1 / sinc_lower(x, H) ** 4
        P, J, D = moments(H)
        g = 1 / sqrt(x) - 1 / sqrt(y)
        z = I(y - x) / (2 * H**2)
        main = I("4.56") * sqrt(2 * T * (1 + H * delta)) * g * P
        q = I("1.7") * y * sqrt(y) * sqrt(G / (2 * (Q0 - H * delta))) * J
        E = 3 / m + 4 * H * T * (I(1) / x**2 - I(1) / y**2)
        t = (
            I("4.56") * g * sqrt(2 * S / (m * H))
            + I("1.7") * y * sqrt(y) * sqrt(Z0 * inv / 2) * D
        )
        if 4 * H * S < x * x:
            kl = Z0 * y * y * inv * 2 * (1 + log(H)) / (I("3.14") * H**2)
            t = min(t, kl)
        cost += F * (z + main + q + E + t) * (V + log(y))
        x = y
        n += 1
    assert x == R and n == 46
    a = I("1.001") * S / R
    h = I("8.15") / sqrt(R * A)
    k = I("4.25") / R * (I(".75") + log(sqrt(R * B) / 2) / 2)
    t = I("2.05") / R + B * (I("1.6") + I(".51") * log(B)) / m
    tail = (a + k) * (V + log(R) + 1) + h * (V + log(R) + 2) + I("1.063") / R + u * t
    margin = budget - cost - tail
    print(
        "required",
        budget.small().fmt(False),
        "middle",
        cost.small().fmt(),
        "tail",
        tail.small().fmt(),
        "slack",
        margin.small().fmt(False),
    )
    assert margin > I(minimum)


if __name__ == "__main__":
    prerequisites()
    checks()
    unbounded()
    row("55.8", 63, 0, ".4", ".551")
    row("55.8", 63, ".4", "1.8", "3.623")
    row("55.8", 63, "1.8", 6, "2.474")
    row(63, 95, 0, "1.2", "1.339")
    row(63, 95, "1.2", "6.4", "4.827")
    row(95, 200, 0, "7.1", ".343")
    print("all six boxes passed")
