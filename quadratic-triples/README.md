# Quadratic Brown–Erdős–Sós densities for triples

[Read the paper](densities.pdf) · [LaTeX source](densities.tex) · [Finite cases](spectra.py) · [Construction and recurrence](ideals.py)

How many triples can one take on $n$ vertices if every $k$ triples must span at least $k+3$ vertices? Fix $k$ and divide the maximum count by $n^2$. Write $\pi(k)$ for its limit as $n$ grows.

This preprint proposes an answer to [Chao, Huang and Liu, Question 5.1](https://arxiv.org/pdf/2609.38115#page=20) for every even $k\ge8$.

| Condition | Proposed density | Examples |
| --- | --- | --- |
| $3\nmid k$ | $3/16$ | $k=8,10,14,16$ |
| $k\equiv 6\pmod{12}$ | $2/11$ | $k=18,30,42$ |
| $12\mid k$ | $L_h/(6L_h-2)$ for $h=k/4$ | $31/184$ at 12, $83431/500584$ at 24 |

The first two cases have small building blocks. A single triple with a pair of triples attached gives three edges for eight covered pairs. Two such pairs of triples sharing the same two tips give four edges for eleven reserved pairs. At multiples of twelve both patterns face an obstruction. The replacement is a recursively constructed family with $L_h$ triples. The density then approaches $1/6$ very quickly. Theorem 1 states the recurrence.

## Reading the proof

- Section 2 constructs the lower bounds. Section 3 develops the common counting lemmas and the finite test.
- Sections 4–7 give the upper bounds needed away from multiples of twelve.
- Sections 8–11 treat multiples of twelve. The cases 12 and 24 have separate arguments. Appendix A explains which finite transitions are checked by the program.

Chao, Huang and Liu proved the odd case and a strict lower bound for all even $k\ge4$. The paper uses the known value for eight due to [Liu and Wang](https://arxiv.org/abs/2612.20709) and [Wu and Peng](https://hexagonmath.org/2612.07701v1). The [lower bound at twelve](https://lefttosolve.com/p/bes-quadratic-12-edge-density) was also previously reported. The scope here is the quadratic case for triples.

## Checks

Run from this directory with assertions enabled.

```sh
uv run spectra.py
uv run ideals.py
```

The first program checks the finite transitions in the proof. At $k=36$ the 44 possible initial lists reduce to 16, 15, 8, 4 and then zero surviving states. The second program generates the 41,715 diamonds for $k=24$ explicitly, checks their dependency counts against the recurrence and prints the proposed densities through $k=48$.

These checks cover finite parts of the argument. The reduction to those parts, the extension to arbitrarily large $k$ and the application of the packing theorem require mathematical review.
