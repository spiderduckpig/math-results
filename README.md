# Mathematical results

**Brian Yu**  ·  Proofs, explicit constructions and reproducible checks

## Papers in this collection

| Result | Main claim | Evidence |
| --- | --- | --- |
| [Separated distances in four dimensions](separated-distances/) · [PDF](separated-distances/arcs.pdf) | For every sufficiently large $n$, diameter below $0.849167n^2$ with all pairwise distances more than one apart. | Preprint and a rational certificate for the constants |
| [Minimum support on slices and multislices](slice-distance/) · [PDF](slice-distance/support.pdf) | Exact binary minimum in every degree, and for larger alphabets through the least symbol count. Includes sharp row-deletion thresholds for subset matrices. | Preprint and small-case checks over three fields |
| [A two-coloring of the four-dimensional grid of side 34](binary-boxes/) · [PDF](binary-boxes/boxes.pdf) | $R_4(2)\ge35$ and a separate box-free set of 668,230 cells. | Full enumeration and a shorter proof using the field of order eight |
| [Products of two factorials](factorial-products/) · [PDF](factorial-products/factorials.pdf) | At most two unordered positive pairs with the same factorial product. Proposed answers to all three of Kane’s conjectures. | Short proof of the limit superior and a computer-assisted proof of the maximum |
| [Quadratic densities for triples](quadratic-triples/) · [PDF](quadratic-triples/densities.pdf) | Proposed exact Brown–Erdős–Sós densities for every even $k\ge8$ when $k$ triples must span at least $k+3$ vertices. | Construction, counting proof and finite checks |
| [Sparse sums of dilates in prime fields](sparse-dilates/) · [PDF](sparse-dilates/sparse.pdf) | Bounded expansion forces a polynomial of bounded degree and height. Exact transfer to characteristic zero at fixed algebraic multipliers. | Proof, an alternative progression argument and finite tests |

The papers here are preprints. Each directory describes the scope of its verification. A finite calculation can establish an explicit construction or check constants in an argument. It does not by itself verify an asymptotic proof.

## Selected formalizations

These projects have their own source repositories, dependencies and build instructions.

| Topic | Statement and sources |
| --- | --- |
| [Erdős 1045](https://github.com/spiderduckpig/erdos-1045-lean) | Maximum product of planar distances at diameter two, with a description of the maximizer for every order. [Proof](https://github.com/spiderduckpig/erdos-1045) · [Atlas](https://github.com/spiderduckpig/erdos-1045-atlas) |
| [Erdős 567(iii)](https://github.com/spiderduckpig/erdos-567) | A superquadratic clique Ramsey lower bound for a subdivision of $K_4$. |
| [Erdős 1060](https://github.com/spiderduckpig/erdos-1060-lean) | **Conditional.** A disproof of the proposed multiplicity bound for $k\sigma(k)$ under one Bateman–Horn instance. [Proof](https://github.com/spiderduckpig/erdos-1060-conditional) |
| [Planar unit distances](https://github.com/spiderduckpig/planar-unit-distances-1048048) | A lower-bound exponent of $1.048048$ along a sequence. [Interactive examples](https://github.com/spiderduckpig/unit-distance-atlas) |
| [The real sum-product problem](https://github.com/spiderduckpig/real-sum-product-1898969) | An upper bound of $1.898969$ for the exponent, with positive witnesses. |
| [The binary Ihara constant](https://github.com/spiderduckpig/binary-ihara) | $A(2)\ge 16382/45843$. |
| [Unit equations](https://github.com/spiderduckpig/four-term-unit-equations) | Exponential lower bounds in four or more variables, addressing Goel’s Question 8.1. |
| [Class field towers](https://github.com/spiderduckpig/martinet-2-class-tower) | A finite Hilbert 2-class field tower for an imaginary quadratic field of 2-class rank four. |

## Reproducing the checks

Each paper includes the commands it uses. The Python scripts run with [uv](https://docs.astral.sh/uv/), with dependencies specified in the script. Run with assertions enabled. The PDFs are built from the included LaTeX sources with [Tectonic](https://tectonic-typesetting.github.io/).
