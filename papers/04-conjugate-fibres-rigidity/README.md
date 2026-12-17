# Paper IV — Conjugate fibres, certificate rigidity, and irrationality exponents

[Christopher D. Long](https://orcid.org/0009-0002-7614-381X) · 12 December 2026 · 29 pages

[Read PDF](../../output/pdf/conjugate-fibres-rigidity.pdf) · [LaTeX](conjugate-fibres-rigidity.tex) · [Bibliography](references.bib) · [Audit and prior work](../../audits/2026-12-12-paper-iv-curve-periods.md)

For a nonzero real $x$, a certificate is a pair of nonzero algebraic numbers $(a,b)$ satisfying $e^{ax}=b$. The paper asks two questions. How well can rationals approximate $x$? How much does the determinant estimate depend on the choice of certificate?

## Companion draft · 16 December 2026

[Rational approximation over the field of curve periods](../../output/pdf/period-approximation.pdf) · [Source](../../research/2026-12/period-approximation/period-approximation.tex) · [Dependencies](../../DEPENDENCIES.md#paper-iv-companion--period-approximation)

The companion treats finite extensions of the curve-period field. Section 4 proposes a solution to Conjecture 10.1 using the curve inequality of Liu, Jiang and Zhang. The bound controls the polynomial degree needed to interpolate specified jets. An effective denominator cutoff remains open. The December 12 manuscript is unchanged.

## Exact exponent

**Theorem 1.2** gives $\mu(x)=2$ for every such $x$. Here $\mu$ denotes the irrationality exponent. The path $t\mapsto e^{tax}$ runs from $1$ to $b$, so integrating $dT/T$ along it gives $ax$. This works even when $b=1$. Division by $a$ puts $x$ in the field of curve periods. Hermite–Lindemann gives transcendence, so [OpenAI’s curve-period theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) applies.

**Corollary 1.4** gives the same exponent for every nonzero real algebraic linear combination of logarithms of algebraic numbers, allowing any logarithm branches. The period field contains each logarithm, and Baker’s theorem gives transcendence of the nonzero sum.

## Least invariant field

For a fixed certificate let $d$ be the degree of $\mathbb{Q}(a,b)$ and $r$ the number of embeddings that preserve the exponential identity. [Chudnovsky, Theorems 10.1 and 10.4](https://arxiv.org/pdf/2610.28079v1#page=29) gives the scalar bound $2d/r$ and identifies $d/r$ as the degree of

$$
K(a,b)=\mathbb{Q}(a^2,b+b^{-1},a(b-b^{-1})).
$$

**Theorem 1.1** compares these fields over all certificates of the same $x$. One field $K_x$ is contained in every other one. Its degree is the minimum of $d/r$ and divides every such ratio. Theorem 8.1 classifies degree one by split and quadratic norm-one tori.

To find all minimizing powers from a single certificate, Section 7.2 gives a finite test.

1. Consider each embedding $g$ with $g(a)=\varepsilon a$ for $\varepsilon=1$ or $-1$.
2. Retain the quotients $g(b)/b^\varepsilon$ that are roots of unity. Let $M$ be the least common multiple of their orders.
3. For a positive integer $N$, the powered certificate $(Na,b^N)$ has invariant field $K_x$ exactly when $M$ divides $N$.

For example, take $a=\sqrt{2}$ and $b=1+\sqrt{2}$. Conjugation sends $a$ to $-a$ and $b$ to $-b^{-1}$. The quotient is $-1$, so $M=2$. Exactly the even powers attain the minimum.

## The bound and the exponent can differ

| Real number | Least field degree | Best scalar bound | Exponent |
| --- | ---: | ---: | ---: |
| $\log(1+\sqrt{2})/\sqrt{2}$ | 1 | 2 | 2 |
| $\log(1+\sqrt{2})$ | 2 | 4 | 2 |
| $\log(1+2^{1/n})$ for any positive integer $n$ | $n$ | $2n$ | 2 |

Sections 3–6 extend the [determinant argument for π](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/README.md) using [Liu–Jiang–Zhang’s interpolation theorem](https://arxiv.org/abs/2610.10192v3). Proposition 6.1 locates the threshold for the specific aggregate estimate used here. Section 10 discusses what additional information could improve the method and leaves effective interpolation open.

Run `python3 scripts/paper_iv_examples.py` from the repository root with SymPy installed to reproduce the [finite checks](../../scripts/paper_iv_examples.py). See the [theorem register](../../THEOREM_STATUS.md) and [dependency map](../../DEPENDENCIES.md) for the scope of the proofs.
