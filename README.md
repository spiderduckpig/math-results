# Mathematical results

Brian Yu

## Selected theorems

**The maximum product of distances ([Erdős #1045](https://www.erdosproblems.com/1045)).** A finite algebraic formula gives the maximum of $\prod_{i\lt j}|z_i-z_j|^2$ over planar $n$-point sets of diameter at most two, resolving the [1958 problem of Erdős, Herzog and Piranian](https://users.renyi.hu/~p_erdos/1958-05.pdf#page=19) for every $n$. The maximizing set is unique up to congruence. For $n\ge3$ it is a regular polygon precisely when $n$ is odd. [Paper](https://github.com/spiderduckpig/erdos-1045/blob/main/paper/Erdos1045.pdf) · [Formula](https://github.com/spiderduckpig/erdos-1045-lean/blob/main/METHOD.md) · [Lean](https://github.com/spiderduckpig/erdos-1045-lean)

<p align="center">
  <img src="figures/diameters.svg" width="610" alt="The maximizing heptagon and the eight- and twelve-point maximizers, with every diameter drawn. The even configurations each have three leaves.">
</p>

*Figure 1.* Diameter graphs of the maximizers. Open circles mark the three leaves that occur for every even $n\ge 6$.

**Negative stepping up ([Erdős #1167](https://www.erdosproblems.com/1167)).** The [cardinal partition implication](https://github.com/google-deepmind/formal-conjectures/blob/7c03ccd3839e2bf74d90a25d7d20090a5e538640/FormalConjectures/ErdosProblems/1167.lean#L45-L66) of Erdős, Hajnal and Rado is independent of ZFC, assuming ZFC is consistent. [Juan Rusakiewicz](https://github.com/jrusakie/erdos-1167/blob/6b3cbf2d6f9dc545495062d6e39208c2157e9ba9/1167/lean/Fragmento/Final.lean#L44-L54) previously used a large-cardinal assumption for the negative direction. The new proof removes that assumption. The implication holds in the constructible universe. In a forcing extension, the partition relation for triples on $2^\chi$ holds while the corresponding relation for pairs on $\chi=\aleph_{\omega_2}$ fails, with countably many colors. [Paper](https://hexagonmath.org/2701.00960v1) · [Lean](https://github.com/spiderduckpig/erdos-1167-lean/tree/8b48ac697a0c833dfc2208822f7a26a68001286f) · [Preflight](https://github.com/spiderduckpig/erdos-1167-lean/actions/runs/53079972318) · [Kernel verification](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/53081585726) · [Erdős Problem a Day review of the Lean proof](https://erdosproblemaday.com/submission/byrjm2)

**Ramsey size-linearity ([Erdős #567(iii)](https://www.erdosproblems.com/567)).** Let $F$ be obtained by subdividing one edge of $K_4$ once. The bound $R(F,K_s)\gg s^{2+\delta}$ for some $\delta\gt 0$ disproves Ramsey size-linearity even against cliques. [Paper](https://github.com/spiderduckpig/erdos-567/blob/main/paper/erdos-567.pdf) · [Lean](https://github.com/spiderduckpig/erdos-567)

**[Martinet’s tower question](https://doi.org/10.1007/BF01389902) (1978).** Five is the least 2-class rank that guarantees an infinite 2-class field tower for imaginary quadratic fields. The field $\mathbb Q(\sqrt{-766227})$ has rank four and tower length three, establishing sharpness of the classical bound. [Paper](https://github.com/spiderduckpig/martinet-2-class-tower/blob/main/paper/martinet.pdf) · [Lean proof of finiteness](https://github.com/spiderduckpig/martinet-2-class-tower)

**Unit equations ([Goel, Question 8.1](https://hexagonmath.org/pdf/2612.01634v1#page=27)).** For each fixed $n\ge4$, the number of nondegenerate solutions to $x_1+\cdots+x_n=1$ in a subgroup of $(\overline{\mathbb Q}^{\times})^n$ can grow exponentially in the rank. This rules out a subexponential bound uniform in the field degree. [Lean](https://github.com/spiderduckpig/four-term-unit-equations) · [Positive eight-term equations](https://github.com/spiderduckpig/eight-term-unit-equations)

**Multiplicity of $k\sigma(k)$ ([Erdős #1060](https://www.erdosproblems.com/1060), conditional).** The Bateman–Horn lower bound for one explicit tuple of 60 polynomials implies that both conjectured bounds fail. For each $0\lt c\lt(\log 2)/248$, the equation $k\sigma(k)=n$ then has more than $n^{c/\log\log n}$ solutions for infinitely many $n$. [Paper and certificate](https://github.com/spiderduckpig/erdos-1060-conditional) · [Lean proof of the implication](https://github.com/spiderduckpig/erdos-1060-lean)

## Preprints

**[Products of two factorials](factorial-products/).** Each positive integer has at most two representations $x!y!$ with $1\le x\le y$. This settles [Kane’s three conjectures](https://math.colgate.edu/~integers/f2/f2.pdf) on ordered representations. [PDF](factorial-products/factorials.pdf)

**[Coprime consecutive divisors](coprime-divisors/).** For squarefree integers with $n$ prime factors, the maximum number $g(n)$ of coprime consecutive divisor pairs satisfies $\sqrt{3}\le\lim_{n\to\infty}g(n)^{1/n}\lt 1.835996$. The exact rate in [Erdős #1100(iii)](https://www.erdosproblems.com/1100) remains open. [PDF](coprime-divisors/divisors.pdf)

**[Boolean complexity of divisors of $X^n-1$](cyclotomic-divisors/).** For almost all squarefree $n$, both parity products in [Ryan, Ward and Ward’s Conjecture 4.1](https://arxiv.org/pdf/1009.5970#page=6) fall short of the maximal height by more than any fixed power of $n$. A finite counterexample occurs at $n=89\cdot127\cdot33871$. [PDF](cyclotomic-divisors/complexity.pdf) · [Integer check](cyclotomic-divisors/example.py)

**[Quadratic Brown–Erdős–Sós densities for triple systems](quadratic-triples/).** A proof of [Camelo, Wang and Zhao’s density theorem](https://arxiv.org/abs/2612.44353) for every even $k\ge8$, with finite certificates for the upper bounds. [PDF](quadratic-triples/densities.pdf)

**[Minimum support on slices and multislices](slice-distance/).** The [rank question of Plaza and Xiang](https://arxiv.org/pdf/1612.08124#page=16) for subset inclusion matrices has an affirmative answer for $n\gt 2r$ and a counterexample at $n=2r$. [PDF](slice-distance/support.pdf)

**[Sparse sums of dilates in prime fields](sparse-dilates/).** Bounded expansion forces the multipliers to satisfy polynomial equations of bounded degree and height. For fixed algebraic coefficients the sparse minimum agrees exactly with its characteristic-zero counterpart. [PDF](sparse-dilates/sparse.pdf)

**[Separated distances in four dimensions](separated-distances/).** The construction lowers the dimension of [Tripodo’s counterexample](https://hexagonmath.org/2612.00034v1) to [Erdős #670](https://www.erdosproblems.com/670) from five to four. Its diameter is below $0.849167n^2$ for all sufficiently large $n$. [PDF](separated-distances/arcs.pdf)

**[Box-free colorings in four dimensions](binary-boxes/).** A two-coloring of $[34]^4$ gives $R_4(2)\ge35$. A separate construction gives $f_4(34)\ge 668\,230$ in [Erdős #1158](https://www.erdosproblems.com/1158). [PDF](binary-boxes/boxes.pdf)

## Further results

- [Planar unit distances](https://github.com/spiderduckpig/planar-unit-distances-1048048). The Lean formalization gives $u(n)\gt n^{1.048048}$ for infinitely many $n$.
- [Real sum–product problem](https://github.com/spiderduckpig/real-sum-product-1898969). Arbitrarily large finite sets $A$ of positive reals satisfy $\max(|A+A|,|AA|)\le |A|^{1.898969}$.
- [Binary Ihara constant](https://github.com/spiderduckpig/binary-ihara). $A(2)\ge 16382/45843$.
- [Totally real fields](https://github.com/spiderduckpig/totally-real-87a). An infinite tower has root discriminant below $571.759379$.
- [Enumeration of finite groups (Erdős #1160)](https://github.com/spiderduckpig/dyadic-group-counts). An alternative proof that the number of groups of order $2^m$ exceeds the total for all smaller orders when $m\ge7$.
