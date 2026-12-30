# Separated distances in four dimensions

Brian Yu  ·  [Preprint (PDF)](arcs.pdf)  ·  [LaTeX source](arcs.tex)

For every sufficiently large $n$, there exists a set of $n$ points in $\mathbb R^4$ of diameter less than $0.849167n^2$ whose $\binom n2$ pairwise distances differ from one another by more than one.

[Tripodo’s counterexample](https://hexagonmath.org/2612.00034v1) to [Erdős #670](https://www.erdosproblems.com/670) gives diameter below $0.85182n^2$ in dimension five. The present construction lowers the dimension to four. It leaves dimensions two and three unresolved.

The construction perturbs two circular arcs in orthogonal planes. A Singer difference set separates the chords within the arcs. A logarithmic parametrization converts the simultaneous constraints on distances between the arcs into a problem of approximation on a torus.

## Computation

The [certificate](certificate.py) verifies the numerical inequalities in §§8–9 using rational arithmetic and explicit Taylor remainders. It bounds the limiting coefficient by

$$
\frac{4339832281250000}{5110693863288363}\lt 0.849167.
$$

The argument gives no explicit threshold for $n$.

```sh
uv run certificate.py
```
