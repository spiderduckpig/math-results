# Minimum support on slices and multislices

Brian Yu  ·  [Preprint (PDF)](support.pdf)  ·  [LaTeX source](support.tex)

Let $\Omega$ consist of the words of length $n$ with prescribed positive symbol counts, and write $m$ for the least count. For polynomials of degree at most $d$ with coefficients in any nontrivial abelian group, the paper determines the minimum nonzero support and classifies the minimizers.

For two symbols the minimum is

$$
D(n,m,d)=
\begin{cases}
1 & d\ge m,\\
\binom{n-d}{m-d} & d\lt m,\ n>2m,\\
2\binom{n-d-1}{m-d-1} & d\lt m,\ n=2m.
\end{cases}
$$

For at least three symbols and $0\le d\le m$ the minimum is $|\Omega|(m)_d/(n)_d$, where $(a)_d$ denotes a falling factorial.

<p align="center">
  <img src="../figures/slices.svg" width="575" alt="Two disjoint edges on four vertices, a disjoint edge and triangle on five vertices, and a four-edge star on five vertices.">
</p>

*Figure 1.* Minimum supports in degree one on words of weight two. Each pair of sites represents a word. The two inequivalent minimizers on five sites both have support four.

## Inclusion matrices

For the inclusion matrix of $r$-sets versus $s$-sets, $0\le s\lt r\le n/2$, the minimum number of row deletions that lowers the rank is $\binom{n-s}{r-s}$ over every field when $n\gt 2r$. At $n=2r$ it is $2\binom{2r-s-1}{r-s-1}$ in characteristic zero. Theorem 4 characterizes the fields for which the latter formula holds. This resolves the [subset question of Plaza and Xiang](https://arxiv.org/pdf/1612.08124#page=16).

## Computation

The [finite checks](check.py) test the support formulas and equality cases over the fields of orders 2, 3 and 5. They also verify the rank drop over $\mathbb Q$ for the two disjoint edges in Figure 1.

```sh
uv run check.py
```
