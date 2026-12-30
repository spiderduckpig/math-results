# A two-coloring of the four-dimensional grid of side 34

Brian Yu  ·  [Preprint (PDF)](boxes.pdf)  ·  [LaTeX source](boxes.tex)

A box in $[n]^4$ is a Cartesian product of four two-element sets. Let $R_4(2)$ denote the least $n$ for which every two-coloring contains a monochromatic box, and let $f_4(n)$ denote the maximum cardinality of a box-free subset.

Extending [Menezes’s coloring](https://arxiv.org/abs/2611.17378) of $[32]^4$ by two symbols in each coordinate gives

$$
R_4(2)\ge 35.
$$

Both color classes have size $668\,168$. Modifying one class without imposing a condition on its complement gives $f_4(34)\ge 668\,230$. These are finite bounds for the grid problem associated with [Erdős #1158](https://www.erdosproblems.com/1158).

## Computation

Fix two values in each of the first two coordinates. A box exists precisely when the intersection of the four corresponding sections contains a rectangle. [The exhaustive check](verify.py) tests all $\binom{34}{2}^2=314\,721$ intersections for each of the three sets. [The second check](corners.py) verifies the cases in the algebraic proof using a different representation of $\mathbb F_8$.

```sh
uv run verify.py
uv run corners.py
```
