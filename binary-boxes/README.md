# A box-free two-coloring of the four-dimensional grid of side 34

Brian Yu · 29 December 2026 · [Paper](boxes.pdf) · [LaTeX](boxes.tex) · [Exhaustive checker](verify.py) · [Corner checks](corners.py)

A box is the product of two distinct entries on each of four axes. The 16 cells may have arbitrary spacing. The coloring extends [Menezes’s construction](https://arxiv.org/abs/2611.17378) on side 32 by two symbols per axis. It gives the lower bound **$R_4(2)\ge35$**.

| Set on the grid | Cells | Intersections checked | Intersections containing a rectangle |
| --- | ---: | ---: | ---: |
| Color 0 | 668,168 | 314,721 | 0 |
| Color 1 | 668,168 | 314,721 | 0 |
| Modified single set | 668,230 | 314,721 | 0 |

The third row is a separate construction for $f_4(34)$. Its complement is unconstrained. These finite results leave the asymptotic exponent in [Erdős 1158](https://www.erdosproblems.com/1158) open.

## Verification

Run from the repository root. Neither script reads a data file.

```sh
uv run binary-boxes/verify.py
uv run binary-boxes/corners.py
```

[verify.py](verify.py) evaluates all 1,336,336 cells. For each pair on axis one and each pair on axis two, intersect the four resulting matrices on the last two axes. A repeated pair of occupied columns on different rows of this intersection is exactly a monochromatic box. The script performs this test for all three sets. It also checks the rectangle detector independently on all 512 binary matrices of order three.

The paper gives a shorter argument using two identities in the field with eight elements. [corners.py](corners.py) reproduces its final case splits using a different representation of the field. To rebuild the paper run `tectonic binary-boxes/boxes.tex`.
