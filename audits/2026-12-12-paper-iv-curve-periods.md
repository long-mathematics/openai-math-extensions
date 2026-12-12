# Paper IV audit · 12 December 2026

[Manuscript](../output/pdf/conjugate-fibres-rigidity.pdf) · [Source](../papers/04-conjugate-fibres-rigidity/conjugate-fibres-rigidity.tex) · [Bibliography](../papers/04-conjugate-fibres-rigidity/references.bib) · [Dependency map](../DEPENDENCIES.md)

## What changed since October?

The [October 12 draft](https://github.com/long-mathematics/openai-math-extensions/blob/51f91cfda408887959b48a48f71280131a0d7428/output/pdf/conjugate-fibres-irrationality-exponents.pdf) gives the scalar bound $2d/r$. The [October 13 revision](https://github.com/long-mathematics/openai-math-extensions/blob/bc45a6906e11db8ca737f803058120b1b88fdf3f/output/pdf/conjugate-fibres-rigidity.pdf) develops rigidity, optimization over powers and the collision estimate. Its Section 10 posed four conjectures.

| October conjecture | December disposition |
| --- | --- |
| 10.1 · Algebraic exponential fibres | Theorem 1.2 gives exponent two for every nonzero real $x$ with $e^{ax}=b$ for nonzero algebraic $a,b$. |
| 10.2 · Algebraic linear forms in logarithms | Corollary 1.4 gives exponent two for every nonzero real value, allowing arbitrary logarithm branches. |
| 10.3 · Unitary defects | Theorem 1.2 applies without imposing the modulus-one condition on the conjugate defects. |
| 10.4 · Effective special-centre interpolation | Still open in the manuscript, now Conjecture 10.1. |

The first three conclusions use OpenAI’s [December 12 release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026). The two declarations used are [membership of every logarithm of an algebraic number](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodBasic.lean#L139-L195) and [the irrationality exponent of an irrational real curve period](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L42-L64). Hermite–Lindemann and [Baker’s theorem](https://doi.org/10.1112/S0025579300003843) supply the required irrationality.

## What does the least-field theorem add?

Theorem 1.1 strengthens the October minimization of degrees to a statement about **field inclusion**. Given any certificate, write $K_N=K(Na,b^N)$. Section 7.2 computes a positive integer $M$ such that

$$
K_N=K_{\gcd(N,M)},\qquad K_N=K_x\ \Longleftrightarrow\ M\mid N.
$$

The proof checks the sign of the action on $a$ when forming the torsion quotients of $b$. It compares certificates in different number fields by passing to a common power. The case $b=1$ uses a nonzero logarithm of unity. The finite search in Corollary 7.5 concerns powers of the certificate. It supplies no denominator threshold for rational approximation.

Two examples separate the least power from the least degree. In Proposition 7.7 the least power can be any positive integer while the least field is rational. In Corollary 9.4 the least power is one while the least degree can be any positive integer.

## Priority and scope

- [G. V. Chudnovsky, Theorems 10.1 and 10.4](https://arxiv.org/pdf/2610.28079v1#page=29) gives the same fixed-certificate bound, invariant field and description of compatible embeddings. The paper also reports an October 11 development for single logarithms and minima over powers on pp. 28–29. Its mathematical edition is dated October 16 and its [arXiv submission](https://arxiv.org/abs/2610.28079v1) October 20. These dates and the Git history alone cannot establish priority for the overlapping results. Paper IV makes no such claim.
- For rational logarithms and quadratic families see [Brown](https://jdb19937.github.io/log-irrationality-measure/logmeasure.pdf), [Liu–Jiang–Zhang](https://arxiv.org/abs/2610.10192v3) and [Casper, Theorem 1](https://github.com/Mattie/math/blob/cfa63e3a5e23a4d4eafb8e77793b6497d679f146/preprints/The-irrationality-exponent-of-real-and-imaginary-quadratic-periods-is-2-October-9-2026/paper.pdf). The [October 9 post by Naslund](https://x.com/Eric_Naslund/status/2108413117407678885) is credited for identifying a family.
- [Dubickas (2012)](https://doi.org/10.1017/S1446788712000183) defines polynomial torsion order. For rational $a$ the minimizing power equals the torsion order of the minimal polynomial of $b$. Remark 7.6 explains how the sign condition changes the test for general $a$. See also [Dubickas (2017)](https://doi.org/10.3336/gm.52.2.03) on degree drops and [Eriksson, Definition 3.1](https://airr.science/papers/ARR-2026-0SV99Q90YJ8E0S7E/versions/v2/) on minimum degree over powers.
- Remark 5.4 computes the limiting minimum when the only constraint on the occupancies is their total mass. Proposition 6.1 bounds what that estimate can prove. The argument does not show that a determinant term realizes the minimizing occupancies. Other approaches can use additional information, such as [the rank of conjugate ratios](https://arxiv.org/abs/2611.35134v1).

## Reproducible checks

Run the [example script](../scripts/paper_iv_examples.py) with Python and SymPy from the repository root. The same checks are part of `make verify`.

```sh
python3 scripts/paper_iv_examples.py
```

| Family | Independent calculation | Cases |
| --- | --- | ---: |
| $a=i$, $b=e^{2\pi i/(4m)}$ | Compare the signed stabilizer index with the real cyclotomic degree for $1\le m\le100$ and $1\le N\le3m$. | 15,150 |
| $a=\sqrt{D}$, $b=j+\sqrt{D}$, $D=j^2\pm1$ | Compute $b^N$ and $b^{-N}$ in the quadratic basis and check the rationality of both invariant generators for $1\le j\le44$, $D>0$, $1\le N\le40$. | 3,480 |
| $a=1$, $b=1+2^{1/n}$ | Eliminate $u$ from $u^n=2$ and $y=(1+u)^N$. Check that the resultant is irreducible of degree $n$ for $1\le n,N\le12$. | 144 |

Christopher D. Long directed the revision. OpenAI Codex developed the least-field argument and examples, drafted the revised text and assisted with the proof and literature checks. The submission declared primarily AI-generated text and no human verification or understanding. The external Lean declarations were inspected without rebuilding the OpenAI development. Paper IV itself has no formal verification. These calculations check examples only.
