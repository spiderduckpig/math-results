# Sparse sums of dilates in prime fields

[Preprint](sparse.pdf) · [LaTeX source](sparse.tex) · [Exact checks](checks.py)

How small can $A+\lambda A$ be when $A$ is a set of $k$ residues modulo a prime $p$? The multiplier can change with the prime. Even a large integer representative can act like a familiar algebraic number, such as a square root of $-1$.

## Results proposed here

- **Rigidity.** If $k$ grows, $k/p$ tends to zero and the expansion factor stays bounded, then $\lambda$ must solve one of a fixed finite list of integer polynomial equations modulo $p$. A longest direction in an arithmetic progression containing the set gives the equation.
- **Exact transfer.** Fix a tuple of algebraic multipliers and reduce them together into a prime field. For all sufficiently large such primes and $1\le k\le cp$, the minimum sumset size is exactly the complex-number minimum at the same $k$. The constant $c>0$ depends on the tuple. The proof preserves the individual equalities between sums. Formula (4) gives a finite list of characteristic-zero problems for any bounded range of expansion factors.
- **Sharp sparse limit.** For any fixed number of summands the bounded part of the minimum expansion factor agrees up to $o(1)$ with the least [Conlon–Lim constant](https://arxiv.org/abs/2508.18586) of a simultaneous algebraic lift. The theorem gives no rate for an expansion factor tending to infinity.

For $A+A+\lambda A$ with $\lambda$ eventually avoiding each fixed rational, the first two limiting minima are $9$ and $5+2\sqrt5$. The first comes from roots of unity of order 3, 4 or 6. The second comes from $\lambda^2\pm\lambda-1=0$. A square grid in the Gaussian integers gives a direct example for 9.

## Checks and dependencies

Run `uv run checks.py` from this directory. It checks 6,344 path points, 220,556 ordered triples and lattice counts in quadratic examples. Two controls show how a carry in progression coordinates or a poor choice of projection can spoil a transfer.

The asymptotic conclusion uses [Conlon and Lim’s Theorem 1.2](https://arxiv.org/pdf/2508.18586#page=3). The appendix gives an alternative proof of the algebraic progression input for exact transfer. Other inputs include [Green and Ruzsa’s structure theorem](https://arxiv.org/abs/math/0505198), their [rectification theorem](https://arxiv.org/abs/math/0403338) and [Tao and Vu’s progression theorem](https://arxiv.org/abs/math/0701005). The computations illustrate parts of the proof. The general argument awaits independent review.
