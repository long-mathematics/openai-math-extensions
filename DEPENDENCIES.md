# Dependency map

The original sources retain the September and October pin at `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`. The additional Paper IV input uses the December 12 commit `0a7d702ba75db81ba09de7600adeefcd637588c1`.

## Paper I — heterogeneous four-state Potts broadcasting

Primary sources:

- OpenAI, [*The Reconstruction Threshold for the Ferromagnetic Four-State Potts Model*](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/README.md) (October 5, 2026).
- OpenAI, [*A Capacity Criterion for Four-State Potts Reconstruction on Trees*](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/README.md) (October 5, 2026).

Logical dependency:

- The necessity direction imports the preserved class of symmetric posterior laws and its moment-saving inequality from Proposition 3.2 of the threshold paper. The source proves the underlying polynomial inequalities by exact rational certificates.
- Closure is needed for arbitrary channel parameters and conditionally independent, nonidentical products; this was checked against the pinned source.
- The sufficiency direction, robust reconstruction corollary, local product identities, erasure argument, and path summation are proved in the Long manuscript and do not invoke that certificate theorem.
- The OpenAI capacity paper supplies the homogeneous bounded-degree comparison theorem being strengthened, not an additional logical hypothesis for the new proof.

## Paper II — robust random $k$-SAT hitting-time variance

Primary sources:

- OpenAI, [*Variance of the Random k-SAT Hitting Time*](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/README.md) (September 27, 2026).
- OpenAI, [*Linear Variance of the Random 3-SAT Hitting Time*](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/README.md) (October 5, 2026).

Logical/provenance role:

- The clause-omission/root-test framework and the critical occupation-potential idea originate in the OpenAI papers.
- The Long manuscript reproves the ingredients it uses in its nonuniform setting, including the one-clause comparison for general $k$, robust potential drift, root-test bounds, occupation estimate, collision bounds, and cap removal. Thus the cited OpenAI results are provenance and comparison sources rather than black-box theorem assumptions in the final proof.

## Paper III — Brownian sampler observation-time stabilization

Primary source:

- OpenAI, [*The free uniform spanning forest is a factor of IID*](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/README.md) (September 25, 2026).

Logical dependency:

- The Long manuscript takes as its sole sampler input the pinned source's complete reconstructed path-law representation for the Brownian sampler.
- After that representation, the stabilization law, independent marking, extreme-value point process, clock transforms, and finite-dimensional Bayes comparison are derived in the Long manuscript.
- The manuscript explicitly does not infer any coding-radius or finitary-factor property from the path-law input.

## Paper IV — conjugate fibres, certificate rigidity, and irrationality exponents

### December 12 revision

- OpenAI, [family 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md), [release history](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026). The two inputs are [irrationality exponent of irrational real curve periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L42-L64) and [membership for every logarithm of an algebraic number](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodBasic.lean#L139-L195).
- Theorem 1.2 uses these facts and Hermite–Lindemann. Corollary 1.4 uses Baker's theorem for linear forms. The least-field theorem and the determinant estimate are independent of the December release.
- [G. V. Chudnovsky, Theorems 10.1 and 10.4](https://arxiv.org/pdf/2610.28079v1#page=29) give the fixed-certificate bound, invariant field and classification of compatible embeddings. Paper IV compares these fields over all certificates and determines which powers attain the minimum. [Conjugate ratios](https://arxiv.org/abs/2611.35134v1) and [conjugate tuples](https://arxiv.org/abs/2611.39117v1) are comparison results.

### Original OpenAI source

- OpenAI, [*The irrationality exponent of π is 2*](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/README.md) (September 24, 2026).

### Geometric and analytic input

- Jingwen Liu, Kai Jiang, and Pingwen Zhang, [*Irrationality exponents of logarithms of positive rational numbers*](https://arxiv.org/abs/2610.10192v3), arXiv:2610.10192v3 (November 5, 2026). Theorem 2 is the interpolation result numbered Theorem 9 in v2.
- The Long manuscript imports their bounded-fibre moving-centre interpolation theorem and their row-translation/Taylor-collision estimates. It writes out the conjugated row identity and checks explicitly that the collision estimate is holomorphic in complex centres and does not require distinct multiplicative fibres.

### Rational and algebraic logarithms

- Dan Brown, [*The irrationality measure of the logarithm of a rational number is 2*](https://jdb19937.github.io/log-irrationality-measure/logmeasure.pdf) (October 7, 2026), with [Lean 4 development](https://github.com/jdb19937/log-irrationality-measure/tree/09aeeb095cebdce6791e24eff7f16d227edcdcb6).
- Brown proves the positive-rational logarithm theorem and formalizes that theorem in Lean. His Proposition 5.1 records the bound $\mu(\log\alpha)\le2[\mathbb Q(\alpha):\mathbb Q]$ for positive real algebraic $\alpha$.
- Brown's interpolation theorem uses a global fibre count. Liu–Jiang–Zhang use the largest multiplicity within one multiplicative fibre. Both hypotheses suffice for the choice $\varkappa=K$ in Paper IV.

### Methodological comparison

- Sean Litsey, [*An Irrationality Measure for Catalan's Constant*](https://hexagonmath.org/2610.00187v2), Hexagon 2610.00187v2 (October 2026).
- Litsey's mixed-determinant perturbation and missing-point energy estimates are cited as related context for retaining defect information continuously. Paper IV does not import these estimates as a black box: its collision-energy optimization is derived directly from the Liu–Jiang–Zhang row-translation and Taylor-collision bounds.

### Quadratic families and powers

- [Eric Naslund’s October 9 post](https://x.com/Eric_Naslund/status/2108413117407678885) identifies the quadratic family. [Casper, Theorem 1](https://github.com/Mattie/math/blob/cfa63e3a5e23a4d4eafb8e77793b6497d679f146/preprints/The-irrationality-exponent-of-real-and-imaginary-quadratic-periods-is-2-October-9-2026/paper.pdf) treats real and imaginary quadratic cases.
- The signed order test specializes to [Dubickas’s polynomial torsion order](https://doi.org/10.1017/S1446788712000183) for rational coefficients in the exponential. See also [degree drops](https://doi.org/10.3336/gm.52.2.03) and [Eriksson, Definition 3.1](https://airr.science/papers/ARR-2026-0SV99Q90YJ8E0S7E/versions/v2/).

### Scalar argument in Paper IV

- Gelfond–Schneider is used to prove certificate-line rigidity and to show that every compatible embedding is the identity or a unique inversion involution. Thus the compatible count in a minimal certificate field is 1 or 2.
- The OpenAI/Liu–Jiang–Zhang determinant architecture is globalized over a number field by simultaneous denominator clearing, a product-formula lower bound, compatible-place analytic estimates, and crude estimates at incompatible embeddings.
- At compatible places the revised proof combines the linear rational-approximation cost and quadratic Taylor-collision energy in one convex optimization, proves the exact transverse row first moment, and obtains a finite-dimensional $2d/r$ barrier for this aggregate scalar architecture.
- The same estimate applies uniformly to all maximal minors. Section 10 asks how to use this Plücker norm bound in an arithmetic argument.
- The scalar theorem is reframed as $\mu(\xi)\le2d$, improved to $\mu(\xi)\le d$ under inversion; equivalently $\mu(\xi)\le2d/r$.
- Rigidity proves that arbitrary scalar-certificate optimization reduces to power saturation. The resulting integer complexity is attained and the complexity-one locus is classified by split and quadratic norm-one tori.
- The least field is attained by a power of every initial certificate. Its degree divides each certificate ratio. Section 7 gives a finite torsion test and a universal sufficient power in terms of the degree of the argument.

## Paper IV companion — period approximation

[Companion source](research/2026-12/period-approximation/period-approximation.tex) · [PDF](output/pdf/period-approximation.pdf)

- Sections 1–3 use the integer subspace theorem with coefficients in the curve-period field at infinity and coordinate forms at the selected primes. See [OpenAI, integer_subspace](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean) and [formalization scope 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md). The new deductions have no Lean verification.
- [Litsey, Sections 2–4 and 7](https://hexagonmath.org/2612.01831v1) supplies the beta and Gamma inputs and the earlier general bound $d(d+1)$. [Darling, Theorem 1](https://hexagonmath.org/2612.02173v1) treats the finite-prime inequality at degree one. [Xiang, Theorem 1.1](https://hexagonmath.org/2612.02052v1) supplies the independence input for the mixed family.
- Section 4 uses [Liu, Jiang and Zhang, Section 2.2](https://arxiv.org/abs/2610.10192v3), especially the weight separation and curve inequality (6)–(7). It combines [Howald's monomial multiplier ideal formula](https://arxiv.org/abs/math/0003232) with [Kawamata–Viehweg vanishing, as stated by Lazarsfeld](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf). This part is independent of the period results.
