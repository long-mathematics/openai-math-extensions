# Paper IV — Conjugate Fibres, Certificate Rigidity, and Irrationality Exponents

[Read PDF](../../output/pdf/conjugate-fibres-rigidity.pdf) · [Canonical LaTeX](conjugate-fibres-rigidity.tex)

**Extends OpenAI:** [The irrationality exponent of π is 2](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/README.md).

**Moving-centre input:** [Liu–Jiang–Zhang, *Irrationality exponents of logarithms of positive rational numbers*](https://arxiv.org/abs/2610.10192v3). The manuscript also compares its logarithm bounds with [Dan Brown’s parallel paper and Lean development](https://github.com/jdb19937/log-irrationality-measure).

For a nonzero real $x$ with $e^{ax}=b$ and nonzero algebraic $a,b$, Paper IV identifies the least invariant field among all certificates. Its degree is the minimum of $d/r$, where $d$ is the certificate field degree and $r$ counts compatible embeddings. A finite test determines exactly which powers attain that minimum. Degree one corresponds to split and quadratic norm-one tori.

The December revision applies [OpenAI’s curve-period theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) to obtain irrationality exponent two for every such $x$ and every nonzero real value of an algebraic linear form in logarithms of algebraic numbers. The scalar determinant estimate still has threshold $2d/r$. For $x=\operatorname{log}(1+2^{1/n})$ its optimized bound is $2n$.

See the repository-level [theorem status](../../THEOREM_STATUS.md) and [dependency map](../../DEPENDENCIES.md).
