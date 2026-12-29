# Minimum support on slices and multislices

Brian Yu · 29 December 2026 · [Paper](support.pdf) · [LaTeX](support.tex) · [Small-case verification](check.py)

Choose a word uniformly from all words with fixed symbol counts. How rarely can a nonzero polynomial of degree at most $d$ be nonzero? Coefficients may come from any abelian group. Support means the set of words on which the function is nonzero.

## Results

Let $n$ be the length, $m$ the least positive symbol count, and $(a)_d$ the falling factorial.

* **Two symbols.** For $d<m$ and unequal counts, the smallest support has size $\binom{n-d}{m-d}$. With equal counts it has size $2\binom{n-d-1}{m-d-1}$. For $d\ge m$ one word suffices.
* **Three or more symbols.** For $d\le m$, the smallest support is a fraction $(m)_d/(n)_d$ of the words, even when several symbols tie for least frequent. For $n\ge4$ and positive $d$ in this range, equality requires prescribing one least frequent symbol at $d$ fixed sites. The paper classifies all minimizers, including the exceptional permutations of three letters.
* **Subset inclusion matrices.** In the matrix of $r$-sets versus $s$-sets, $0\le s<r\le n/2$, the fewest row deletions that lower rank over any field is $\binom{n-s}{r-s}$ when $n>2r$. Section 5 gives the smaller sharp threshold at $n=2r$ in characteristic zero and a criterion for it to hold over other fields.

A useful small example is the incidence matrix of the six pairs of four points against the four points. Over the rationals its rank drops from four to three when the rows for the two disjoint pairs $12$ and $34$ are deleted. The four remaining rows annihilate $(1,1,-1,-1)$. This gives a negative answer on the boundary to the [subset question of Plaza and Xiang](https://arxiv.org/pdf/1612.08124#page=16).

## What to check

The arguments are written proofs. The binary results use disjoint swaps and restrictions in Sections 2–4. The multislice proof in Sections 6–8 takes a maximal family of swaps with nonzero alternating sum. Removing all but one swap reduces the problem to the differences of a degree-one function, forcing a collection of nonzero differences to occur together.

Run from the repository root with assertions enabled.

```sh
uv run slice-distance/check.py
```

The script tests the minimum and its equality cases using coordinate symmetry and linear algebra over the fields of orders 2, 3 and 5. On selected slices it generates the space directly from the swap conditions as a cross-check. It also computes the rational ranks in the four-point example. These finite tests are supplementary.

The general case above the smallest multiplicity for three or more symbols, and the balanced matrix threshold when the criterion in Theorem 4 fails, are outside the results here.

For context see [Amireddy, Behera, Srinivasan and Sudan](https://arxiv.org/abs/2507.03193) on polynomial distance and [Grosu, Person and Szabó](https://arxiv.org/abs/1306.2197) on inclusion matrices. To rebuild the paper, run `tectonic slice-distance/support.tex`.
