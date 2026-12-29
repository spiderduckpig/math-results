# How many pairs of factorials have the same product?

[Read the preprint](factorials.pdf) · [LaTeX source](factorials.tex) · [Short spans](spans.py) · [Long spans](estimates.py)

The proposed theorem is that at most **two unordered pairs** of positive integers $x,y$ can have the same product $x!y!$. For example, $720 = 1!6! = 3!5!$. Allowing zero adds $0!6!$.

This would give all three values proposed on page 1 of [Kane (2005)](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/INTEGERS/papers/f2/f2.pdf).

| Ordered pairs | Claimed value |
| --- | ---: |
| Maximum, allowing zero | 6 |
| Limit superior, positive indices | 4 |
| Maximum, positive indices | 4 |

Section 2 gives a short separate proof of the limit superior using [Matomäki et al., Proposition 5.1](https://arxiv.org/pdf/2106.03335#page=25). The absolute bound uses a determinant inequality followed by a comparison of the prime divisors of two intervals. The extra condition that both intervals admit matching cuts is important. The general classification in [Erdős problem 388](https://www.erdosproblems.com/388) remains outside the argument.

## Reproduction

Run in this directory with assertions enabled.

```sh
uv run spans.py
uv run estimates.py
```

* The first program checks 533 pairs of lengths and performs 216,806 exact searches. It finds the two outer equalities $2\cdots6=8\cdots10$ and $8\cdots14=63\cdots66$ within the search bounds. All 26 ways of cutting these pairs of intervals fail.
* The second checks numerical constants and six rectangles that cover the bounded range in Section 9. It rounds outwards using only integer arithmetic. The least certified lower bound for the margin is 0.343.

The programs check finite parts of the proof. The argument also uses [Oliveira e Silva, Herzog and Pardi, Table 8](https://denisevellachemla.eu/empirical-verification-of-the-even-CG.pdf#page=18) for prime gaps and [bounds on the Chebyshev function](https://arxiv.org/pdf/2002.11068#page=2). The published prime-gap calculation has not been repeated here. This is a research preprint and the mathematical argument is open for review.
