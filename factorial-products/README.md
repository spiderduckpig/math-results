# Products of two factorials

Brian Yu  ·  [Preprint (PDF)](factorials.pdf)  ·  [LaTeX source](factorials.tex)

Every positive integer $T$ has at most two representations $T=x!y!$ with $1\le x\le y$. The bound is attained for infinitely many $T$, since

$$
(k!)! = 1!\,(k!)! = k!\,(k!-1)! \qquad (k\ge 3).
$$

Let $N_+(T)$ count ordered representations with positive indices, and let $N_0(T)$ allow zero. The three extrema conjectured by [Kane (2005)](https://math.colgate.edu/~integers/f2/f2.pdf) are

$$
\max_T N_0(T)=6,\qquad
\limsup_{T\to\infty}N_+(T)=\max_T N_+(T)=4.
$$

The proof combines a determinant estimate for two disjoint intervals with bounds on the large prime factors of their common product. Section 2 gives an independent proof of the limit superior using [Matomäki et al., Proposition 5.1](https://arxiv.org/pdf/2106.03335#page=25). The classification of all coincidences in [Erdős #388](https://www.erdosproblems.com/388) is a separate problem.

## Computation

The [short-interval computation](spans.py) covers 533 pairs of lengths. The two surviving outer identities admit none of the 26 possible simultaneous cuts. A [second computation](estimates.py) verifies the six parameter regions in §9 by outward rounding. The proof also uses the published prime-gap data of [Oliveira e Silva, Herzog and Pardi, Table 8](https://denisevellachemla.eu/empirical-verification-of-the-even-CG.pdf#page=18) and [explicit Chebyshev bounds](https://arxiv.org/pdf/2002.11068#page=2).

```sh
uv run spans.py
uv run estimates.py
```
