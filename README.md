# Mathematical results

**Brian Yu** · [Explore the shapes in Erdős #1045](https://spiderduckpig.github.io/erdos-1045-atlas/) · [Explore unit distances](https://spiderduckpig.github.io/unit-distance-atlas/)

| Question | What the result settles |
| --- | --- |
| [Erdős #1045](#erdos-1045) | **Solved for every number of points.** One shape maximizes the product of all distances. The proof gives an exact rule for finding it. |
| [Erdős #567(iii)](#erdos-567) | **Disproved.** A five-vertex graph breaks the proposed Ramsey bound even against a complete graph. This settles part (iii). |
| [Martinet’s 1978 question](#martinet) | **Solved.** A single number field decides between the last two possible answers. The threshold is five. |
| [Erdős #1060](#erdos-1060) | **Conditional disproof.** Both proposed bounds fail if one specific prediction about primes holds. |
| [Goel’s Question 8.1](#goel) | **Disproved for four or more variables** when the bound must work across number fields of any degree. |

[Other questions answered in the papers](#papers) · [Bounds and constructions](#bounds) · [Extensions and alternative proofs](#extensions) · [How to check the results](#verification)

## Five questions and their answers

Each of these results has a formal proof in Lean, a program that checks each step of the reasoning. For #1060 the program checks the implication from the stated assumption.

<a id="erdos-1045"></a>

### 1. Which arrangement of points wins? · Erdős #1045

Place points on a sheet of paper so that no two are more than two inches apart. Measure every pairwise distance and multiply the measurements together. A single pair too close together can spoil an otherwise good arrangement. Which shape gives the largest product?

**There is exactly one best shape for every number of points**, allowing for moving, turning and relabeling it. For odd sizes from three onward, a regular polygon wins. For even sizes from four onward, the regular polygon loses. The solution gives a finite rule for computing the exact maximum in every case. The formal problem counts each distance twice, which squares the score and leaves the winner unchanged.

[![The best shapes for 12 and 14 points. The highlighted segments join pairs at the maximum allowed distance.](https://raw.githubusercontent.com/spiderduckpig/erdos-1045-atlas/b413b20a9563abb6808100544b861cc68bf1557f/preview.png)](https://spiderduckpig.github.io/erdos-1045-atlas/)

[Try the interactive atlas](https://spiderduckpig.github.io/erdos-1045-atlas/). Switch between 11 and 12 points and watch what happens to the longest segments. For every even size from six onward, exactly three points have just one partner at the maximum distance.

The [1958 problem of Erdős, Herzog and Piranian](https://users.renyi.hu/~p_erdos/1958-05.pdf#page=19) asks for the maximum. The solution also determines every arrangement attaining it. The [proof overview](https://github.com/spiderduckpig/erdos-1045-lean#relation-to-earlier-work) gives the earlier work on odd and large even sizes.

[Original question](https://www.erdosproblems.com/1045) · [Paper](https://github.com/spiderduckpig/erdos-1045/blob/main/paper/Erdos1045.pdf) · [Exact value rule](https://github.com/spiderduckpig/erdos-1045-lean/blob/main/METHOD.md) · **[Lean proof for every size](https://github.com/spiderduckpig/erdos-1045-lean)**

<a id="erdos-567"></a>

### 2. How large must a network get before a pattern is unavoidable? · Erdős #567(iii)

Draw a pentagon and add two diagonals that share no endpoint. Now take a much larger set of vertices. Join every pair and color the connection red or blue. How many vertices force either a red copy of that pentagon with its diagonals, or a group of $s$ vertices whose connections are all blue?

**The proposed linear bound fails.** A fully connected group of $s$ vertices has about $s^2/2$ connections. The conjectured bound would force one of the patterns once the network had a constant times that many vertices. The construction avoids both patterns even with more than $c s^{2+\delta}$ vertices for fixed positive $c$ and $\delta$. Eventually it beats every proposed constant.

This resolves part **(iii)**. The cube and the complete bipartite graph in parts (i) and (ii) are separate questions.

[Original question](https://www.erdosproblems.com/567) · [Paper, version 2](https://github.com/spiderduckpig/erdos-567/blob/main/paper/erdos-567.pdf) · **[Lean proof](https://github.com/spiderduckpig/erdos-567)**

<a id="martinet"></a>

### 3. When must a tower of number fields grow forever? · Martinet’s question

Starting with an imaginary quadratic field, one can build a sequence of larger number systems by repeating the same operation. Sometimes this process stops. The **2-class rank** measures how many independent choices are available at the first step.

Martinet narrowed the threshold for guaranteed infinite growth to four or five in 1978. **The answer is five.** The field $\mathbb{Q}(\sqrt{-766227})$ has rank four, yet its tower stops. This one example rules out four. The classical theorem at rank five gives the other half of the answer.

Lean proves that the tower stops within three steps. The paper proves that it takes exactly three.

[Original question, §7](https://doi.org/10.1007/BF01389902) · [Paper](https://github.com/spiderduckpig/martinet-2-class-tower/blob/main/paper/martinet.pdf) · **[Lean counterexample](https://github.com/spiderduckpig/martinet-2-class-tower)**

<a id="erdos-1060"></a>

### 4. How many numbers can give the same answer? · Erdős #1060

Take a positive integer, add up its positive divisors, then multiply the sum by the original integer. Different inputs can give the same result. For example,

$$
12(1+2+3+4+6+12) = 336 = 14(1+2+7+14).
$$

Erdős asked how many inputs can share a single output. Could that count always be bounded by a fixed power of the number of digits in the output?

**Under one explicit assumption about primes, the answer is no.** The construction turns choices between pairs of numbers into a family of inputs with exactly the same output. It also breaks the more generous of the two bounds Erdős proposed.

The remaining assumption concerns 60 specific polynomials. It asks that they all take prime values at the same input often enough, as predicted by the Bateman–Horn conjecture. Lean verifies the polynomials and the implication. **An unconditional answer remains open in this work.**

[Original question](https://www.erdosproblems.com/1060) · [Paper and certificate](https://github.com/spiderduckpig/erdos-1060-conditional) · **[Conditional Lean proof](https://github.com/spiderduckpig/erdos-1060-lean)**

<a id="goel"></a>

### 5. How many ways can a few numbers add up to one? · Goel’s Question 8.1

Start with a few lists of numbers. Generate more lists by multiplying or dividing them entry by entry. How often can the entries add up to one? Can the number of solutions grow exponentially with the number of independent generators, even when the list length stays fixed?

**Yes, already with four terms.** The construction works for every fixed number of terms from four onward, with no cancellation from a group of terms adding to zero. It rules out a proposed subexponential bound uniform across fields. The degree of the number field can grow. The two- and three-term cases are outside this result.

A separate eight-term result gives more than $1.31^r$ different sets of eight distinct positive numbers summing to one in a single group of rank $r$, for every sufficiently large $r$.

[Goel’s question, pp. 26–27](https://hexagonmath.org/pdf/2612.01634v1#page=27) · **[Lean proof for four or more terms](https://github.com/spiderduckpig/four-term-unit-equations)** · [Eight positive terms](https://github.com/spiderduckpig/eight-term-unit-equations)

<a id="papers"></a>

## Questions answered in the preprints

These are written mathematical arguments. The accompanying programs check specific calculations, constructions and examples. Each paper links the steps that use them.

### Can three different pairs of factorials have the same product?

**No, for positive inputs.** For example, $720=1!\times6!=3!\times5!$. The paper proves that no product has a third pair of positive integers, ignoring the order of the two factors. Counting the two orders separately gives a maximum of four. Allowing $0!=1$ raises it to six.

This gives all three values in [Kane’s 2005 conjectures](https://math.colgate.edu/~integers/f2/f2.pdf), including the result that four ordered representations recur for arbitrarily large products. The broader classification in [Erdős #388](https://www.erdosproblems.com/388) remains separate.

[Factorial products](factorial-products/) · [Paper](factorial-products/factorials.pdf)

### How many three-person teams can you form under a local rule?

Pick $k$. Any $k$ teams must include at least $k+3$ different players between them. Each team is a distinct set of three players. For example, if $k=12$, any twelve teams need at least fifteen players.

The paper answers [Chao, Huang and Liu’s Question 5.1](https://arxiv.org/pdf/2609.38115#page=20) for **every even $k$ from eight onward**. It gives the exact leading fraction of the square of the player count. At $k=12$ that fraction is $31/184$, about 16.85%. Both a construction and an upper bound are needed to pin it down. This resolves a particular family within the Brown–Erdős–Sós problem.

[Quadratic densities for triples](quadratic-triples/) · [Paper](quadratic-triples/densities.pdf)

### How many records can disappear before information is lost?

Suppose you know the sum of two players’ scores for every pair of four players. Lose the records for the pair {1, 2} and the pair {3, 4}. Four sums survive. You can now add a point to players 1 and 2 and subtract a point from players 3 and 4. All four surviving sums stay the same.

This small example breaks a proposed guarantee at its boundary. The paper answers the [subset question of Plaza and Xiang](https://arxiv.org/pdf/1612.08124#page=16) by proving the exact deletion threshold away from that boundary and explaining when it drops. It also determines how rarely a low-degree polynomial can be nonzero on words with fixed letter counts, in every degree for two letters and through the smallest letter count for larger alphabets.

[Minimum support and rank](slice-distance/) · [Paper](slice-distance/support.pdf)

### When can arithmetic on a clock imitate ordinary arithmetic?

Pick a set $A$ of positions on a clock with a prime number of ticks. How few positions can you reach by computing $a+\lambda b$ for all $a,b$ in $A$, wrapping around the clock?

The paper shows that if the set grows while occupying a vanishing fraction of the clock, keeping the number of outputs within a fixed multiple of the input size forces the multiplier to satisfy one of finitely many polynomial equations. For fixed algebraic multipliers in the stated range, the minimum is **exactly the same** as for complex numbers. The proof preserves which sums coincide.

[Sparse sums of dilates](sparse-dilates/) · [Paper](sparse-dilates/sparse.pdf)

<a id="bounds"></a>

## Bounds and constructions

These results put limits on what the final answers can be. A construction can show what is possible. A universal bound must cover every allowed example.

| Problem | What was proved |
| --- | --- |
| [Planar unit distances · Erdős #90](https://github.com/spiderduckpig/planar-unit-distances-1048048) | **Lower bound, Lean.** For arbitrarily large sizes $n$, there are arrangements of $n$ points with more than $n^{1.048048}$ pairs exactly one unit apart. The construction gives examples at a sequence of sizes. The optimal exponent is unknown. [Explore two drawings](https://spiderduckpig.github.io/unit-distance-atlas/). |
| [Real sums and products](https://github.com/spiderduckpig/real-sum-product-1898969) | **Upper bound on the minimum, Lean.** There are arbitrarily large sets of $n$ positive numbers for which both the list of distinct pairwise sums and the list of distinct products have at most $n^{1.898969}$ entries. Neither operation is guaranteed to produce nearly $n^2$ distinct answers. |
| [Four-dimensional boxes · Erdős #1158](binary-boxes/) | **Finite lower bound, exhaustively checked.** A red-blue coloring of all **1,336,336** cells on a grid of side 34 avoids every single-color box with 16 corners. It extends [Menezes’s side-32 construction](https://arxiv.org/abs/2611.17378). The first side length forcing a box is at least 35. The asymptotic question remains open here. [Paper](binary-boxes/boxes.pdf). |
| [Binary Ihara constant](https://github.com/spiderduckpig/binary-ihara) | **Lower bound, Lean.** How many points with binary coordinates can a curve have relative to its complexity, measured by its genus? Along curves of growing genus the limit superior of the best ratio is at least $16382/45843$, about $0.35735$. |
| [Totally real number fields](https://github.com/spiderduckpig/totally-real-87a) | **Upper bound, written proof and finite checks.** An infinite tower keeps the root discriminant, a measure of arithmetic complexity per degree, below $571.759379$ even as the degrees grow without bound. |

<a id="extensions"></a>

## Extensions and alternative proofs

### Erdős #670 · A counterexample in four dimensions

Take $n$ points and list the distance between each pair. Require every two entries on the list to differ by at least one. Must the longest distance be at least about $n^2$ in every fixed dimension?

[John Tripodo](https://hexagonmath.org/2612.00034v1) had already shown that the answer is **no**, first in 29 dimensions and then in five. **This paper brings the counterexample down to four dimensions.** It gives a longest distance below $0.849167n^2$ for every sufficiently large $n$. A small shift along one direction changes many distances at once, doing the work of the missing coordinate. The two- and three-dimensional cases are left open here.

[Written proof and numerical certificate](separated-distances/) · [Paper](separated-distances/arcs.pdf)

### Erdős #1160 · An alternative proof about finite groups

How many different multiplication tables can satisfy the group rules, counting relabelings only once? Among all sizes up to a power of two, the power of two wins. Starting at 128, it beats **all smaller sizes combined**. The paper gives a different proof of these previously established comparisons and checks the exact cutoff.

[Paper, previous proofs and computational checks](https://github.com/spiderduckpig/dyadic-group-counts)

<a id="verification"></a>

## How to check the results

**Lean** is a proof assistant. It checks the logical steps of a proof against a precise mathematical statement. For a conditional theorem it checks what follows from the assumption. Each linked Lean repository includes its own statement, source and build instructions.

The six papers stored here include PDF and LaTeX files. Each folder explains how to run its checks with [uv](https://docs.astral.sh/uv/). Run them with assertions enabled. The PDFs build with [Tectonic](https://tectonic-typesetting.github.io/). The manuscripts are preprints. The checks described here are separate from peer review and do not establish priority.
