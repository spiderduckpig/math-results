# Coprime consecutive divisors of squarefree integers

Brian Yu  ·  [Preprint (PDF)](divisors.pdf)  ·  [LaTeX source](divisors.tex)

For a squarefree integer with $n$ prime factors, count the coprime pairs of consecutive divisors in increasing order. Let $g(n)$ be the maximum of this count. For the exponential growth rate in [Erdős #1100(iii)](https://www.erdosproblems.com/1100), the bounds are

$$
\sqrt{3}\le \gamma=\lim_{n\to\infty}g(n)^{1/n}\le R_* = 1.8359959142\ldots.
$$

The ternary construction gives $g(n)\gg 3^{n/2}/n^{0.278395358836}$. An entropy estimate for the prime factors omitted by two pairs gives $g(n)\le 1.174\,n(1+\log n)R_*^n$. For comparison, the six-position construction and complement estimate in [Osorio Oviedo’s notes](https://github.com/osvo/erdos-1100-growth/tree/9a678fffc789e8369d88227b4722ea2757baaced) give $1.6382603484\ldots\le\gamma\lt 1.84546$.

The exact rate remains open. Theorem 2 reduces equality at the lower endpoint to a finite inequality for disjoint subsets with a common difference of sums. Each pair is weighted by the inverse geometric mean of the two representation counts.

## Verification

[The verifier](verify.py) checks the lower-bound exponent and the rational certificate in Section 6. It constructs both meshes, checks the interval cover in [the table of tangent points](planes.txt), and verifies all 7,698,760 inequalities using integer and rational arithmetic. [The worked example](example.py) sorts the full set of 32,768 subset sums for the construction in Section 3.

```sh
uv run verify.py
uv run example.py
```

The two scripts use only the Python standard library. To rebuild the paper, run `tectonic divisors.tex`.
