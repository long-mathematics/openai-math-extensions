# Theorem status

This register describes the current claims of the four canonical manuscripts. Compilation and executable checks are not independent peer review or formal verification.

## Paper I — heterogeneous four-state Potts broadcasting

**Established in the manuscript**

- For every locally finite deterministic rooted tree and edge parameters $0<\lambda_e\le q<1$, reconstruction is equivalent to positivity of the stated $L^3$ capacity with path weights given by products of squared edge eigenvalues.
- The result does not assume a uniform degree bound or a positive lower bound on the channel parameters.
- Positive capacity implies robust reconstruction after every fixed nonzero additional terminal Potts channel.
- Quadratic root posterior information is comparable, up to constants depending only on $q$, with capacity truncated at one.
- Without a uniform contraction bound, reconstruction implies positivity of an edge-weighted necessary capacity using the weight $1-\lambda_e^4$.
- On one ray, the weighted capacity criterion is exact.

**External mathematical input**

- The necessity direction under uniform contraction imports the preserved-class four-state posterior moment-saving inequality from the pinned OpenAI threshold preprint.
- The sufficiency direction and its robust version do not use that imported certificate theorem.

**Open in this repository**

- A full weighted-capacity converse for arbitrary trees when the channel parameters may approach one.
- Random-tree and block-model consequences are not claimed.

## Paper II — robust random $k$-SAT hitting-time variance

**Established in the manuscript**

- For each fixed $k\ge3$, independent, not necessarily identically distributed proper-clause streams satisfying fixed two-sided pointwise comparison with the uniform proper-clause law have variance $O(n)$ for the first unsatisfiable prefix.
- The same linear upper bound holds uniformly for every fixed linear clipping horizon.
- No temporal stationarity or regularity is assumed.
- A lower pointwise comparison alone does not force linear fluctuations: the manuscript gives an admissible lower-only example with uniformly bounded hitting-time second moment.

**Open in this repository**

- Whether the full two-sided comparison hypothesis forces a matching $\Omega(n)$ lower variance bound.
- Sub-Gaussian tails at scale $\sqrt n$ are not claimed.
- Extensions replacing global pointwise comparison by weaker local assumptions are suggested but not proved.

## Paper III — Brownian sampler observation-time stabilization

**Established in the manuscript**

- Conditional on the sampled configuration, the coordinate stabilization marks are independent and have law $4\chi_1^2$; hence the entire mark field is independent of the sampled configuration.
- Exact finite-set stabilization, defect-count, confidence-horizon, unequal-rate, and deterministic-clock formulas follow.
- The rescaled extreme stabilization point process converges to a Poisson point process with intensity $e^{-x}\,dx$, yielding the Gumbel maximum law.
- The finite-dimensional Gaussian observation model satisfies the stated entropy--MMSE identity and supplies a Bayes benchmark.

**Scope boundary**

- These random times measure observation time after the reconstructed path is available. They are not coding radii and do not prove that the OpenAI factor map is finitary.

## Paper IV — conjugate fibres, certificate rigidity, and irrationality exponents

**12 December 2026** · [Manuscript](output/pdf/conjugate-fibres-rigidity.pdf) · [October conjectures and priority audit](audits/2026-12-12-paper-iv-curve-periods.md)

- Theorem 1.1 identifies a least field among the invariant fields of all certificates of a fixed real number. Its degree is the minimum of $d/r$ and divides each such ratio. Section 7 computes the exact divisibility criterion for attaining the minimum.
- Theorem 1.2 gives $\mu(\xi)=2$ whenever $\xi$ is real and nonzero and $e^{a\xi}=b$ with nonzero algebraic $a,b$. The former unitary-defect conjecture follows with no additional hypothesis.
- Corollary 1.4 gives exponent two for every nonzero real value of an algebraic linear form in logarithms of algebraic numbers. Both exponent statements use [OpenAI's curve-period theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md). The manuscript supplies the reduction and uses classical transcendence theorems.
- For $x_n=\log(1+2^{1/n})$ the optimized scalar bound is $2n$ while $\mu(x_n)=2$.

**Scalar results**

- If $e^{a\xi}=b$ is an algebraic exponential certificate with minimal certificate field $F=\mathbb Q(a,b)$ of degree $d$, then $\mu(\xi)\le2d$.
- If $F$ has the inversion involution $a\mapsto-a$, $b\mapsto b^{-1}$, then $\mu(\xi)\le d$. Equivalently, $\mu(\xi)\le2d/r$, where the compatible count $r$ is proved to lie in $\{1,2\}$.
- All algebraic exponential certificates for a fixed nonzero real $\xi$ have coefficients on one rational line.
- Every compatible embedding is either the identity or the unique inversion involution. In particular, the scalar compatible-fibre mechanism cannot produce three or more distinct compatible embeddings in the minimal field.
- Optimization over all scalar certificates reduces to powers of any one certificate. The resulting intrinsic complexity $\kappa_{\exp}(\xi)$ is a positive integer, is attained, and equals the eventual constant value along sufficiently divisible powers; $\mu(\xi)\le2\kappa_{\exp}(\xi)$.
- Scalar complexity one is classified by one-dimensional tori over $\mathbb Q$: split rational logarithms and quadratic norm-one tori, including the completed quadratic artanh/arctan family and its torsion boundary.
- For positive algebraic $\alpha\ne1$, the exact scalar complexity of $\log\alpha$ is the power degree $d_{\mathrm{pow}}(\alpha)$, giving $\mu(\log\alpha)\le2d_{\mathrm{pow}}(\alpha)$.
- For nonzero real algebraic $\lambda$, Corollary 9.6 gives $\kappa_{\exp}(\lambda\pi)=[\mathbb Q(\lambda^2):\mathbb Q]$ and $\mu(\lambda\pi)=2$. Corollary 9.7 gives exponent two for every nonzero real argument of a nonzero algebraic number. Section 9 also treats relative norm-one fibres and rational projective invariance.
- The compatible-place proof jointly optimizes the rational-approximation and Taylor-collision penalties. It also proves the row first-moment asymptotic $\bar\beta_H=\frac{m}{m+2}\theta+O(H^{-1})$ and a finite-dimensional barrier showing that the resulting aggregate scalar estimate cannot cross the threshold $2d/r$.
- The compatible-place bound is uniform over all maximal minors, giving the corresponding analytic bound for every fixed norm of the full Plücker vector.

**External mathematical input and provenance**

- The determinant proof uses the bounded-fibre moving-centre interpolation theorem and the analytic row-translation/collision estimates of Liu–Jiang–Zhang, with the complex-centre and repeated-fibre transfer checked explicitly in the manuscript.
- Dan Brown independently proved the positive-rational logarithm theorem, formalized that theorem in Lean 4, and recorded the degree bound for logarithms of positive real algebraic numbers.
- Eric Naslund identified the quadratic family in an October 9 post. Casper’s quadratic-period paper proves the real and imaginary quadratic cases. Chudnovsky’s [Theorems 10.1 and 10.4](https://arxiv.org/pdf/2610.28079v1#page=29) also give the fixed-certificate bound and rigidity.
- Sean Litsey’s Catalan irrationality-measure paper is cited as contemporary methodological context for mixed-determinant perturbation and continuous defect optimization; the collision-energy lemma in Paper IV is derived directly from the Liu–Jiang–Zhang row-translation and collision inputs.

**Scope and open questions**

- The $2d/r$ threshold concerns the aggregate scalar determinant estimate. The classification by tori characterizes complexity one.
- The December 12 manuscript leaves effective special-centre interpolation open (October Conjecture 10.4, now Conjecture 10.1). The finite test for powers gives no effective rational-approximation threshold. Section 10 also discusses an alternative proof using maximal minors and the question of near-compatible powers.

## Paper IV companion — period approximation

[December 16 research draft](output/pdf/period-approximation.pdf) · [Source](research/2026-12/period-approximation/period-approximation.tex) · [Inputs](DEPENDENCIES.md#paper-iv-companion--period-approximation)

The following claims await independent review. Here $F$ is the curve-period field. The degree $d$ in this note measures an extension of $F$, unlike the certificate degree in Paper IV.

- **Theorem 1.** For real irrational $x$ of degree $d$ over $F$, the draft obtains $\mu(x)\le 2d$ with a finite-prime refinement. It uses all powers of the minimal polynomial up to a chosen degree. The sum of orders is maximal for this polynomial space and coefficient field.
- **Corollary 2 and Section 2.** The support in the power basis determines the degree of a Gamma sum. For $\Gamma(1/3)+\Gamma(1/4)$ the upper bound decreases from 156 to 24. Section 2 also identifies a family of mixed rational functions with exponent two.
- **Theorems 3 and 4.** The linear-form estimate assumes rational linear independence. The simultaneous estimate assumes algebraic independence over the rationals.
- **Theorem 5.** The proposed proof of Conjecture 10.1 uses the separated weights and strict curve inequality of Liu, Jiang and Zhang. It gives a uniform degree threshold for all centres satisfying the fibre hypotheses.

The problem of exponent two for every real irrational algebraic over $F$ remains open here. The estimate for $\sqrt{\pi}$ is still 4. The interpolation bound does not give an effective denominator threshold.

## Paper IV companion addendum — effective curve-period approximation

[December 22 research note](research/2026-12/period-approximation/effective-curve-period-rank-two.md) · [Exact checker](scripts/check_effective_curve_periods.py)

- Rank-two effectivity reduces to an effective short-window lattice emptiness result or an effective full-rank approximation packet (equivalent up to exponent slack).
- For a primitive degree $N$ Veronese vector of a reduced fraction, the minimum integer hyperplane-normal height is exactly the vector height to the power $1/N$.
- The explicit symmetric-power filtration makes the deduction of exponent $2d$ effective **conditional on** a single-solution small-hyperplane estimate below that height barrier for period coefficients. Rank two alone does not supply this higher-dimensional estimate.
- An isolated-exception example identifies why a finite bound on separated counterexample chains does not imply an input-dependent height cutoff.
- Rational interval checks certify finite lower bounds through denominator $10^{12}$ for pi, log 2, zeta(3), Catalan's constant and the complete elliptic integral with parameter 1/2. These are finite statements only.
- **Open:** the finite-scale arithmetic-tensor separation estimate with effective input-dependent constants. Neither the general effective exponent-two theorem nor the effective finite-extension theorem is claimed. The new note has a separate internal audit and no independent external review.

**Single-sample tensor flag addendum.** [Research note](research/2026-12/period-approximation/single-sample-flags.md) · [exact checker](scripts/check_single_sample_flags.py).

- Exact divided-power/Plücker formulas give an explicit normalized flag of every middle exterior rank from a single primitive approximation, with quadratic log-tilt amplification in the tensor degree.
- That family compresses integrally to a single Veronese highest-weight module of dimension $K+1$ with explicitly controlled saturation factors (each divides a binomial coefficient); mixed products from the same sample similarly compress to one module.
- Nonuniversal hyperplane normals obey the sharp height exponent $1/K$ up to explicit fixed-degree factors. Amplification alone gives no exponent improvement; the effective finite-scale tensor estimate is still open.
- Exact finite tests verify 1,440 flag-minor identities, 126 flag packets and 30 intertwiner equalities. The elementary results have internal adversarial checks, not external review.

**Cross-chart continuation.** [Research note](research/2026-12/period-approximation/cross-chart-separation.md) · [exact checker](scripts/check_cross_chart_separation.py).

- Fixed rational binary-form charts and their tensor products retain the compressed height barrier; resultant bounds control primitive normalization. Fixed algebraic coefficients admit a componentwise version.
- A finite-scale auxiliary polynomial jet condition with strict coefficient-height margin suffices to exclude a single exceptional fraction. Constructing the small jets from independent period data remains open.
- Classical adjacent logarithmic Padé forms give an effective all-height single-fraction bound with exponent tending to two as the integer argument parameter increases. Their exact exterior determinant is computed, including its finite-prime support. This does not give exponent two for a fixed transcendental logarithm.
- Fast exact checker: 505 projective checks, 404 tensor packets, 117 log interval packets, 108 adjacent determinants and 80 jet identities. Internal audit only; no new priority or general effectiveness claim.

**Independent-comparison low-jet continuation.** [Research note](research/2026-12/period-approximation/low-jet-comparison-audit.md) · [exact checker](scripts/check_low_jet_comparisons.py).

- Explicit one-block rank-two lower-jet detection follows from a near-root count and reciprocal coefficient bound. For distinct comparison slopes, a confluent Vandermonde determinant gives quantitative independent jet nondegeneracy. These are lower bounds, not a construction of small integral upper jets.
- The pinned qualitative curve-period polynomial-approximation theorem excludes a uniform fixed-degree strict-height upper-jet packet at all sufficiently large ordinary scales. The earlier criterion is a valid implication conditional on an exceptional sample, not an unconditional packet-existence claim.
- The full-rank normalized jet lattice is the exact symmetric quotient lattice of the rank-two comparison. Every successive minimum is comparable, with explicit degree constants, to the corresponding product of the two base minima. A fixed-degree power-saving full-rank packet therefore requires effective rank-two second-minimum control.
- Conditional on the pinned qualitative theorem for the curve-period field, a late-digit continued-fraction construction in the field generated by pi proves that numerical programs plus polynomial-relation/sign decidability and exponent two cannot yield uniform effective cutoffs. Exact geometric presentations are not covered by this obstruction.
- Exact checks: 81 Hermite determinants, 162 inverse bounds, 60 reciprocal/jet checks, 360 jet-product identities, four exhaustive rank-two lattice minima, 1,424 Gram bounds and 12 continued-fraction identities. The general effective single-solution theorem remains open; internal audit only.
