# Separated distances on two circles in four dimensions

Brian Yu · 29 December 2026 · [Paper](arcs.pdf) · [LaTeX](arcs.tex) · [Certificate](certificate.py)

For every sufficiently large $n$, the proposed construction places $n$ points in $\mathbb R^4$ of diameter less than $0.849167n^2$. Each distance exceeds one. Two distinct unordered pairs have distances differing by more than one.

This answers the four-dimensional case of [Erdős 670](https://www.erdosproblems.com/670) negatively if the proof holds. [John Tripodo’s construction in five dimensions](https://hexagonmath.org/2612.00034v1) gives the bound $0.85182n^2$. The argument here leaves dimensions two and three open.

## How it works

Two arcs in orthogonal planes share a Singer difference set. That takes care of distances within the arcs. For distances between arcs, fixing a point on the second arc gives a row of distances to the first. One displacement has to put several rows in the right positions at once.

The logarithmic coordinate in Section 2 makes a displacement act at a different rate in every row. Section 4 aligns those rows on a torus. Residues assigned according to the local density of marks keep labels from colliding. Sections 5 and 6 check that the adjustment also preserves the separation of the original chords.

## Verification

From the root of the repository, run

```sh
uv run separated-distances/certificate.py
```

The script checks every numerical comparison in Sections 8 and 9 using fractions, Taylor remainders and squared distances. It gives a lower bound of $123822783/125000000$ for the retained fraction in the limiting integral. It also exercises the residue rule on 160 synthetic cases and exhibits collisions when each of three safeguards is removed separately.

The asymptotic construction and phase argument are mathematical proofs submitted for scrutiny. The computation gives no practical starting value of $n$, and there is no claim of formal verification.

To rebuild the paper, run `tectonic separated-distances/arcs.tex`.
