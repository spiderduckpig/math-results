# Quadratic Brown–Erdős–Sós densities for triple systems

Brian Yu  ·  [Preprint (PDF)](densities.pdf)  ·  [LaTeX source](densities.tex)

Let $f_3(n;k+2,k)$ be the maximum number of edges in a triple system on $n$ vertices in which every $k$ edges span at least $k+3$ vertices. For each fixed even $k\ge8$, the answer to [Chao, Huang and Liu, Question 5.1](https://arxiv.org/pdf/2609.38115#page=20) is

$$
\lim_{n\to\infty}\frac{f_3(n;k+2,k)}{n^2}=
\begin{cases}
3/16 & 3\nmid k,\\
2/11 & k\equiv6\pmod{12},\\
L_{k/4}/(6L_{k/4}-2) & 12\mid k.
\end{cases}
$$

Theorem 1 gives the recurrence for $L_h$. At $k=12$ and $24$ the densities are $31/184$ and $83431/500584$, respectively. Along multiples of twelve they converge to $1/6$.

<p align="center">
  <img src="../figures/triples.svg" width="530" alt="The first configuration consists of abc, auv and buv. The second consists of xuv, yuv, xst and yst, with xy reserved.">
</p>

*Figure 1.* The two packing constructions of §2. Shading denotes triples. The dashed pair belongs to the reserved set but lies in no triple. A seed with $e$ triples and $j$ reserved pairs contributes $e/(2j)$ to the density.

Chao, Huang and Liu settled the odd case. The value at $k=8$ is due to [Liu and Wang](https://arxiv.org/abs/2612.20709) and [Wu and Peng](https://hexagonmath.org/2612.07701v1). The [lower bound at twelve](https://lefttosolve.com/p/bes-quadratic-12-edge-density) was also known.

## Computation

The [finite case analysis](spectra.py) implements the state enumeration in Appendix A. [The recurrence check](ideals.py) independently constructs the $41\,715$ diamonds at $k=24$ and compares their dependency counts with Theorem 1.

```sh
uv run spectra.py
uv run ideals.py
```
