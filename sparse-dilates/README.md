# Sparse sums of dilates in prime fields

Brian Yu  ·  [Preprint (PDF)](sparse.pdf)  ·  [LaTeX source](sparse.tex)

Let $A\subset\mathbb F_p$ with $k=|A|\to\infty$ and $k=o(p)$. If $|A+\lambda A|\le Bk$ for $\lambda\ne0$, then $\lambda$ is a root modulo $p$ of one of finitely many nonzero integer polynomials depending only on $B$.

For a fixed tuple of nonzero algebraic coefficients $\alpha=(\alpha_0,\ldots,\alpha_{r-1})$ with $\alpha_0=1$ and any simultaneous reduction $\lambda$ modulo a sufficiently large prime $p$, one has

$$
\min_{\substack{A\subset\mathbb F_p\\ |A|=k}}
\left|\sum_i\lambda_i A\right|=
\min_{\substack{V\subset\mathbb C\\ |V|=k}}
\left|\sum_i\alpha_i V\right|
\qquad (1\le k\le c_\alpha p).
$$

The transfer preserves all coincidences between representations in the sumset. For varying coefficients and a fixed number of summands, Theorem 2 identifies the minimum expansion ratio, up to $o(1)$ in the bounded range, with the least [Conlon–Lim constant](https://arxiv.org/pdf/2508.18586#page=3) of a simultaneous algebraic lift.

For $A+A+\lambda A$, if $\lambda$ eventually avoids every fixed rational, the two smallest limiting ratios are $9$ and $5+2\sqrt5$.

## Computation

The [supplementary calculations](checks.py) verify the transfer on finite examples, compare $220\,556$ ordered triples and enumerate lattice points in the quadratic constructions.

```sh
uv run checks.py
```
