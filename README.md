# OpenAI Math Extensions

Four research manuscripts by **Christopher D. Long** extending results from [OpenAI Math](https://github.com/openai/math). The [dependency map](DEPENDENCIES.md) links to the exact versions used in each paper.

**22 December 2026** · [Effective curve-period approximation](research/2026-12/period-approximation/effective-curve-period-rank-two.md) — quantitative rank-two and single-solution Veronese reductions, an isolated-exception obstruction, and [exact finite benchmarks](scripts/check_effective_curve_periods.py). The [single-sample tensor flag theorem](research/2026-12/period-approximation/single-sample-flags.md) identifies the exact exterior-power coordinates and saturated Veronese compression. The [cross-chart continuation](research/2026-12/period-approximation/cross-chart-separation.md) proves fixed rational-chart height barriers, a finite-scale jet criterion, and an explicit adjacent logarithmic Padé packet. The [low-jet audit](research/2026-12/period-approximation/low-jet-comparison-audit.md) proves explicit one-block detection, independent-chart Hermite bounds and symmetric jet-lattice minima; it distinguishes lower detection from the still-missing upper packet. The arithmetic tensor separation estimate remains open.

**16 December 2026** · [Paper IV companion draft](output/pdf/period-approximation.pdf) · [LaTeX](research/2026-12/period-approximation/period-approximation.tex) · [Results and open questions](THEOREM_STATUS.md#paper-iv-companion--period-approximation). Using the curve-period subspace theorem, the draft bounds the irrationality exponent of a real irrational of degree $d$ over the curve-period field by $2d$. It also gives a proposed proof of Conjecture 10.1 with a uniform interpolation threshold. Both arguments await independent review.

**12 December 2026** · [Paper IV](papers/04-conjugate-fibres-rigidity/README.md) identifies the least invariant field across all exponential certificates for a fixed nonzero real number. Applying [OpenAI’s curve-period theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) settles [three conjectures from the October draft](audits/2026-12-12-paper-iv-curve-periods.md).

## Read the papers

| Paper | Manuscript | PDF | LaTeX |
| --- | --- | --- | --- |
| **I** | **A Sharp Capacity Criterion for Heterogeneous Four-State Potts Broadcasting on Trees** | [Read PDF](output/pdf/heterogeneous-potts-capacity.pdf) | [Source](papers/01-heterogeneous-potts-capacity/heterogeneous-potts-capacity.tex) |
| **II** | **A Robust Linear Upper Bound for the Variance of Random $k$-SAT Hitting Times** | [Read PDF](output/pdf/robust-random-k-sat-variance.pdf) | [Source](papers/02-robust-random-k-sat-variance/robust-random-k-sat-variance.tex) |
| **III** | **Exact Observation-Time Stabilization Laws for the Brownian Factor-of-IID Sampler** | [Read PDF](output/pdf/brownian-sampler-stabilization.pdf) | [Source](papers/03-brownian-sampler-stabilization/brownian-sampler-stabilization.tex) |
| **IV** | **Conjugate fibres, certificate rigidity, and irrationality exponents** | [Read PDF](output/pdf/conjugate-fibres-rigidity.pdf) | [Source](papers/04-conjugate-fibres-rigidity/conjugate-fibres-rigidity.tex) |

The PDFs are committed snapshots compiled from the linked canonical sources. Intermediate LaTeX files are kept out of the repository. The paper numbers are stable identifiers. Each manuscript can be read independently.

## Paper guide

### Paper I — Heterogeneous four-state Potts capacity

[Read PDF](output/pdf/heterogeneous-potts-capacity.pdf) · [LaTeX](papers/01-heterogeneous-potts-capacity/heterogeneous-potts-capacity.tex)

Extends OpenAI: [The Reconstruction Threshold for the Ferromagnetic Four-State Potts Model](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/README.md) and [A Capacity Criterion for Four-State Potts Reconstruction on Trees](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/README.md).

For edge-dependent four-state Potts channels satisfying a common strict upper contraction bound, reconstruction on every locally finite deterministic rooted tree is equivalent to positivity of the associated $L^3$ nonlinear capacity. The manuscript removes the bounded-degree and homogeneous-channel assumptions, proves robust reconstruction under every fixed nonzero terminal channel, and obtains two-sided comparison between capacity and quadratic posterior information.

Without a uniform contraction bound, it proves an edge-weighted necessary capacity statement with weight $1-\lambda_e^4$ and shows that this weighted criterion is exact on one ray. The full weighted converse on arbitrary trees remains open.

### Paper II — Robust random $k$-SAT hitting-time variance

[Read PDF](output/pdf/robust-random-k-sat-variance.pdf) · [LaTeX](papers/02-robust-random-k-sat-variance/robust-random-k-sat-variance.tex)

Extends OpenAI: [Variance of the Random k-SAT Hitting Time](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/README.md) and [Linear Variance of the Random 3-SAT Hitting Time](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/README.md).

For every fixed $k\ge 3$, independent proper-clause streams whose time-dependent laws are uniformly comparable with the uniform proper-clause law satisfy a uniform $O(n)$ upper bound for the variance of the first unsatisfiable prefix. The proof allows arbitrary deterministic time dependence and isolates the distinct roles of conditional-density comparison, root-incidence control, and the lower survival bound.

The manuscript does not claim a matching lower bound under the full two-sided comparison hypothesis. It also records why the available second-moment deletion argument does not by itself yield sub-Gaussian tails.

### Paper III — Brownian sampler stabilization

[Read PDF](output/pdf/brownian-sampler-stabilization.pdf) · [LaTeX](papers/03-brownian-sampler-stabilization/brownian-sampler-stabilization.tex)

Extends OpenAI: [The free uniform spanning forest is a factor of IID](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/README.md).

For the natural midpoint readout of the OpenAI Brownian sampler, the coordinate stabilization marks are independent with common law $4\chi_1^2$ and are independent of the sampled binary configuration. The manuscript derives exact finite-set and defect-count laws, an extremal Poisson point-process limit, unequal-rate and deterministic-clock formulas, and an entropy--MMSE comparison with the full Bayes decoder.

These are observation-time statements after the reconstructed path has been formed. They are not finitary-factor or coding-radius statements.

### Paper IV — Conjugate fibres, certificate rigidity, and irrationality exponents

[Read PDF](output/pdf/conjugate-fibres-rigidity.pdf) · [LaTeX](papers/04-conjugate-fibres-rigidity/conjugate-fibres-rigidity.tex) · [Results and examples](papers/04-conjugate-fibres-rigidity/README.md) · [December audit](audits/2026-12-12-paper-iv-curve-periods.md)

Let $x$ be a nonzero real number with $e^{ax}=b$ for nonzero algebraic $a,b$. **The irrationality exponent of $x$ is exactly 2.** The same holds for every nonzero real value of an algebraic linear form in logarithms of algebraic numbers, with any choice of branches. Both conclusions follow from [OpenAI’s December theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) and classical transcendence results.

How much can the earlier determinant method prove? For a certificate $(a,b)$ the bound is $2d/r$, where $d$ is the degree of the field generated by $a,b$ over the rationals and $r$ counts embeddings preserving the exponential identity. Paper IV identifies a least invariant field across all certificates. Its degree gives the minimum of $d/r$, and a finite test determines exactly which powers attain it.

The gap can be arbitrarily large. For $x_n=\log(1+2^{1/n})$ with $n\ge 1$ an integer, the best bound from this scalar estimate is $2n$, while the exponent is always 2.

## Status and provenance

- [Theorem status](THEOREM_STATUS.md) records proved statements, scope boundaries, and open strengthenings.
- [Dependency map](DEPENDENCIES.md) identifies the exact OpenAI inputs and which directions use them.
- [Initial audit](audits/2026-10-11-initial-audit.md) records the first repository-level audit and repair pass.

The [October research archive](research/2026-10/README.md) preserves earlier manuscripts and computations. The [December audit](audits/2026-12-12-paper-iv-curve-periods.md) compares the results of Paper IV with prior work and records the role of AI assistance. The repository checks cover compilation and selected calculations. They do not establish the proofs.

## Build and verification

On Debian/Ubuntu:

```sh
sudo apt-get install latexmk biber texlive-bibtex-extra texlive-latex-extra texlive-fonts-recommended texlive-science lmodern poppler-utils python3 python3-sympy make
```

From the repository root:

```sh
make test
make verify
make check
```

`make verify` runs the [symbolic checks for Paper I](scripts/potts_local_audit.py) and the [exact examples for Paper IV](scripts/paper_iv_examples.py). The [companion tests](tests/test_period_approximation.py) check finite instances of the order sums, finite-prime factors and Gamma stabilizers. The [PDF manifest](output/pdf/manifest.json) records source hashes, PDF hashes and page counts. Intermediate files stay in `.build/`.

Run `make pdf` after editing a manuscript to regenerate the PDFs and manifest. `make check` compares the rebuilt text with the committed snapshots, including page layout. The [GitHub workflow](.github/workflows/latex.yml) runs on Ubuntu 24.04. Other TeX releases can change spacing and line breaks.

## Repository layout

```text
papers/                     four current manuscripts with stable Paper I--IV identities
audits/                     mathematical audit and provenance records
research/                   dated research sources and computations
scripts/                    build checks and exact verification
output/pdf/                 committed PDF snapshots and manifest
tests/                      repository regression tests
```

## License

Repository-authored code and documentation are available under the [MIT License](LICENSE). Individual manuscript copyright remains with the author. OpenAI manuscripts are cited as external sources and are not vendored here.
