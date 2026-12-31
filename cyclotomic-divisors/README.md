# Boolean complexity of divisors of $X^n-1$

Brian Yu · 31 December 2026

[Read the preprint](complexity.pdf) · [LaTeX source](complexity.tex) · [Check the counterexample](example.py)

Let $H(f)$ be the largest absolute value of a coefficient of $f$, and let $B(n)$ be the largest height of an integral divisor of $X^n-1$. For squarefree $n$, form two products of cyclotomic polynomials $\Phi_d$ with $d\mid n$. The first uses all $d$ with an even number of prime factors, the second all $d$ with an odd number.

[Ryan, Ward and Ward, Conjecture 4.1](https://arxiv.org/pdf/1009.5970#page=6) predicts that one of these two products attains $B(n)$. **Both can fall short.** For every fixed $A>0$, both heights are less than $B(n)/n^A$ for almost all squarefree $n$. This also holds among squarefree shifts $p+a$ of primes for each fixed nonzero integer $a$.

Theorem 2 quantifies how complicated a rule for selecting the factors must be to get within a polynomial factor of the maximum. For $w=\omega(n)$, its degree over $\mathbb F_2$ is at least a constant times $\log w/\log\log w$. Its real threshold degree is at least a constant times the square root of that quantity.

## A finite counterexample

Take $p=89$, $q=127$ and $r=33871$, so $n=pqr=382843913$. The product $F=\Phi_{pq}\Phi_{pr}\Phi_{qr}$ already beats both candidates.

| Polynomial | Height | First exponent attaining the height | Coefficient |
|---|---:|---:|---:|
| Even product, with constant term normalized to $+1$ | 963,336 | 3,194,937 | −963,336 |
| Odd product | 964,827 | 70,147,021 | 964,827 |
| $F$ | **968,725** | 3,432,085 | −968,725 |

This establishes $B(n)\ge 968725$. The counterexample does not require the exact value of $B(n)$.

## Reproduction

Run the integer check in this directory with `uv run example.py`. It uses the Python standard library. It first compares the method of Section 2 with direct polynomial multiplication at three smaller orders, then computes the table using a running sum for each residue class modulo $pq$. The asymptotic proof is independent of the script.

To rebuild the paper, run `tectonic complexity.tex`.
