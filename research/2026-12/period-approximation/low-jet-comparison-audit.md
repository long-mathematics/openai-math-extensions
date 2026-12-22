# Single-sample low jets: effective detection, independent comparisons, and upper-packet obstruction

22 December 2026 · Research continuation for Christopher D. Long.

**Status.** Explicit rank-two one-block jet *lower* detection, an independent-chart Hermite bound, an all-successive-minima comparison for the genuine symmetric jet lattice, and a computability obstruction are proved below. The prior strict-height upper-jet criterion is only a contradiction device conditional on an exceptional sample; it cannot be a uniform fixed-degree construction at ordinary scales. The general effective single-solution arithmetic tensor separation theorem remains open. No numbered manuscript is changed, and no priority claim is made for classical polynomial, lattice, or interpolation machinery.

This note follows [cross-chart separation](cross-chart-separation.md), [single-sample flags](single-sample-flags.md) and [rank-two reduction](effective-curve-period-rank-two.md).

## 1. Source audit: direction of the jet estimate

All OpenAI source references use the pinned commit `0a7d702ba75db81ba09de7600adeefcd637588c1`:

* [Comparison.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Comparison.lean) defines an invertible comparison matrix at each infinite place, with common rational surjections intertwining the Betti and de Rham matrices. Its closure under sums, products and quotients does not assert any integer upper-jet packet.
* [Jets/Spec.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/Spec.lean), `JetEstimate.detect`, finds a coefficient of small displacement degree and size **at least** an exponential lower bound. It does not construct a polynomial with all specified jets small. With one block the spacing premise is vacuous; other premises, including the two-sided tilt bound and degree/scale requirements, remain.
* [Jets/Local.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/Local.lean), `Jets.detect`, works at the tilted place by restricting to a slice; [Jets/Global.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/Global.lean) transfers nonvanishing in the finite-place algebraic case using the product formula. [Boost/Stage.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Boost/Stage.lean) uses detected high jets to propagate a lower bound to a favorable low-view coefficient. [Boost/Transfer.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Boost/Transfer.lean) uses that detection during displacement and propagation. Neither direction is the simultaneous upper estimate sought here.
* [Key.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Key.lean#L257-L279), `Unbounded.spaced`, remains a separate multi-sample input.

The following elementary estimates isolate the one-block lower bound and the full-rank upper-bound objective without claiming the entire booster works with one sample.

## 2. Effective one-block jet detection

For a polynomial $f$ write $f^{[j]}=f^{(j)}/j!$. Let $D\ge1$, $f\in\mathbb Z[T]$ nonzero of degree at most $D$ and coefficient height at most $H\ge1$. Let $t\in\mathbb C$ with $0<|t|<2/3$.

**Theorem 1.** There exists $0\le j\le r$ with

$$
|f^{[j]}(t)|\ge \frac{|t|^D}{(D+1)4^D},\qquad
r\le \frac{\log(H\sqrt{D+1})}{\log(2/(3|t|))}.
$$

Here $r$ can be taken to be the number, counted with multiplicity, of roots of $f$ in the disk of center $t$ and radius $|t|/2$. This includes neither zero roots at the origin nor any requirement to separate roots within the disk.

**Proof.** Write $f(T)=T^k g(T)$ with $g(0)\ne0$ integer. Let $a$ be its leading coefficient and let $\rho$ run over the roots of $g$. The Mahler product $M=|a|\prod_\rho\max(1,|\rho|)$ satisfies $M\le H\sqrt{D+1}$: the mean of $\log|g|$ on the unit circle equals $\log M$ by factorization and the elementary circle mean of each linear factor; Jensen's inequality and Parseval bound this by the logarithm of the coefficient Euclidean norm. Every root in the indicated disk is nonzero and has modulus at most $3|t|/2<1$. Since $|g(0)|=M\prod_{|\rho|<1}|\rho|\ge1$, we have $1\le M(3|t|/2)^r$. This gives the count.

Now factor the translated polynomial as $f(t+Z)=P(Z)Q(Z)$, where $P$ is monic with exactly the $r$ near roots and $Q$ includes the original leading coefficient and the remaining $m=d-r$ factors, $d=\deg f$. Then $|Q(0)|\ge (|t|/2)^m$. For $0\le i\le r$, the formal reciprocal coefficients satisfy

$$
|[Z^i]Q(Z)^{-1}|\le |Q(0)|^{-1}\binom{m+i-1}{i}(2/|t|)^i.
$$

Indeed expand reciprocal linear factors as geometric series; the $m=0$ case uses just the constant reciprocal, with higher coefficients zero. For $m\ge1$ the binomial factor is at most $2^d$ for all $i\le r$. The coefficient $[Z^r](f(t+Z)/Q(Z))$ equals $1$. Thus the maximum of the first $r+1$ divided derivatives is at least

$$
\frac{|Q(0)|(|t|/2)^r}{(r+1)2^d}
\ge \frac{|t|^d}{(r+1)4^d}.
$$

This implies the asserted weaker degree $D$ bound, including constant polynomials.

**Quantitative single sample.** Fix real $0<a\le b$ and $0<\delta\le1$, put $c=a\delta/4$, and suppose $q^{-b}\le |t|\le q^{-a}$ and $H\le q^{cD}$. Take $q\ge2$ sufficiently large that $q^{a/2}\ge3/2$ and $q^c\ge\sqrt2$ (enlarge slightly if necessary for $|t|<2/3$). Since $D+1\le2^D$,

$$
r\le\delta D,\qquad
\max_{0\le j\le\lfloor\delta D\rfloor}|f^{[j]}(t)|
\ge \frac{q^{-bD}}{(D+1)4^D}.
$$

All constants are explicit. This uses just one tilted direction, not a collection of spaced samples. The lower cutoff on $|t|$ is essential for a uniform bound linear in $D\log q$; the first theorem itself applies without a prescribed cutoff but retains the actual defect.

**Transfer to a high comparison.** Let $F(X,Y)=X^D f(Y/X)$ and let $B$ be an invertible two-by-two complex comparison matrix, with first column $v=v_1(1,t)^t$, $v_1\ne0$. Write $F(B(X,Y)^t)=\sum_{i=0}^D b_i X^{D-i}Y^i$. If $C\ge1$ bounds the absolute values of the entries of $B^{-1}$, then

$$
\max_{0\le i\le r}|b_i|
\ge \frac{|t|^D}{(D+1)^2(12C)^D}.
$$

For $B^{-1}(1,t+Z)^t=(a_0+a_1Z,a_2Z)^t$ we have $|a_0|\le2C$, $|a_1|,|a_2|\le C$. Substitution expresses $f^{[j]}(t)$ in terms of $b_0,\ldots,b_j$ only, each multiplier bounded by $(3C)^D$ using the coefficient sum norm. Combine with Theorem 1. In particular when $C\le q^A$, the lower bound is $q^{-(A+b)D}/((D+1)^2 12^D)$ under the two-sided tilt premise. This is a concrete one-block rank-two version of lower jet detection, not the upper jet construction.

For the unimodular completion of a fraction in the earlier notes, the first column of the high chart $A_\xi X$ has slope $p/q-\xi$. The needed lower tilt cutoff amounts to an effective finite irrationality exponent; mere existence of a finite exponent does not provide it. An arbitrarily small defect is not allowed to be replaced by a conveniently sized one.

## 3. Independent comparison directions: exact confluent determinant

Suppose distinct certified projective directions have finite slopes $t_1,\ldots,t_s\in\mathbb C$. Use positive multiplicities $r_i$ with $\sum r_i=D+1$. The combined linear map from the coefficients of $f$ to the jets $f^{[j]}(t_i)$ for $0\le j<r_i$ has determinant

$$
\Delta=\prod_{i<h}(t_h-t_i)^{r_i r_h}.
$$

In particular, set $\rho=\min(1,\min_{i<h}|t_i-t_h|)$, with empty minimum interpreted as $1$, and $L=(1+B_0)^D$ for $B_0\ge\max_i|t_i|$. For every nonzero integer polynomial of degree at most $D$,

$$
\max_{i,\,0\le j<r_i}|f^{[j]}(t_i)|
\ge \frac{\rho^{\sum_{i<h}r_i r_h}}{(D+1)!L^D}.
$$

**Proof.** In the monic Newton-Hermite basis $\prod_{h<i}(T-t_h)^{r_h}(T-t_i)^j$, listed in increasing degree, the coefficient change has determinant one. The combined jet matrix is lower triangular: later basis functions have all prior listed jets zero. The diagonal coefficient for index $(i,j)$ is $\prod_{h<i}(t_i-t_h)^{r_h}$. Multiplication gives the determinant. In the ordinary monomial basis the entries are bounded by $L$ since $\binom{k}{j}B_0^{k-j}\le (1+B_0)^k$. The adjugate gives inverse row sums bounded by $(D+1)!L^D/|\Delta|$. A nonzero integer coefficient vector has norm at least one, proving the lower estimate.

For supplied genuinely distinct comparison directions, this gives a finite-scale nondegeneracy certificate without requiring every direction to be tilted. Bounds on inverse chart matrices transfer such estimates to homogeneous chart jets as in §2. With fixed distinct limits for the slopes, positive $\rho$ and bounds on the chart inverses can be computed by certified enclosures; exact equality tests can handle the preliminary distinctness question when available. Distinctness must be proved or supplied, not presumed merely because two bases have different names. More than one direction provides genuine independent *test functionals on the polynomial space* when this determinant is nonzero; the functions need not be independent motivic periods.

**Low-order, one-scale corollary without a lower tilt cutoff.** Fix $0<\delta\le1$ and $s>1/\delta$ distinct chart directions with uniformly bounded slopes, uniformly positive pairwise separation $\rho$, and inverse-chart entries bounded by $C$. For $D+1\ge s$ and $(s\delta-1)D\ge1$, choose positive $r_i\le\lfloor\delta D\rfloor+1$ summing to $D+1$; this is possible since the total capacity is at least $D+1$. The determinant estimate detects a jet of order at most $\delta D$ in at least one chart, regardless of how small any particular tilted slope is. Transfer to that chart's homogeneous jet coefficients uses the same triangular substitution as in §2, now with multiplier bound $((2+B_0)C)^D$ instead of $(3C)^D$ (since $|a_0|\le (1+B_0)C$). The negative log of the resulting lower bound is at most

$$
\tfrac12(D+1)^2\log(1/\rho)+D^2\log(1+B_0)
+\log((D+1)!)+D\log((2+B_0)C)+\log(D+1).
$$

Thus for fixed comparison bounds and $D=O(\log q)$ it is $O(D\log q)$, and for $D=o(\log q)$ it is $o(D\log q)$; the constants are supplied by the displayed expression. This is a finite-scale independent-direction alternative to the lower-tilt input for lower jet detection. The chart in which the lower bound is found is not prescribed and may not have the favorable weights of the original booster. It is not a substitute for that weighted propagation or an upper-packet construction.

Neither this determinant nor mere invertibility of de Rham and Betti comparisons produces small integral upper jets. In fact if the combined fixed chart jets are all specified below the displayed lower bound, the only integer polynomial is zero. With fewer than $D+1$ tests, real linear independence still gives no integer vector with the required height and errors.

## 4. Correction to the upper-jet construction and a stronger alternative

Recall the prior sufficient condition: for fixed denominator $q$, find $f\ne0$ with $H(f)\le q^\kappa$, $0\le\kappa<1$, and

$$
|f^{[j]}(\xi)|\le q^{-D+j(2+\varepsilon)}/(2(D+1)).
$$

Then Taylor's identity at an exceptional rational point contradicts integrality and the rational-root theorem. The implication is sound. **Uniform construction at ordinary scales is impossible at fixed $D$.**

Indeed, [ApproximationAndSubspace.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean), theorem `polynomial_approximation`, for a transcendental curve-period $\xi$, gives for each $D\ge1$ and $\eta>0$, eventually for all heights $H$, the lower bound $|f(\xi)|\ge H^{-D-\eta}$ for every nonzero integer polynomial of degree at most $D$ and height at most $H$. For $0<\kappa<1$, choose $\eta>0$ with $\kappa(D+\eta)<D$ and take $H=q^\kappa$. This eventually contradicts even the required zeroth jet. For $\kappa=0$ the set of possible polynomials is finite and all values nonzero. This uses the pinned qualitative theorem as an external input; it gives no effective cutoff.

There is also a direct geometry warning: a coefficient cube of height $H$ intersected with $|f(\xi)|\le z$ has volume at most $2z(2H)^D$, by slicing along the integer constant-term coordinate. At the strict-height target this is at most $2^D q^{-D(1-\kappa)}/(D+1)$, going to zero. Additional upper-jet constraints only shrink it. Volume alone provides no Minkowski construction, though special individual lattice points are not ruled out by this volume bound.

Thus the strict-height criterion can be used only within a contradiction from a hypothetical exceptional sample, or with changing degree/other genuinely new data. This correction does not refute the separation theorem or the prior sufficient implication.

**Full-rank alternative.** Allow large polynomial height. For $q\ge2$ put $\tau=2+\varepsilon$ and define the normalized degree $D$ jet lattice

$$
\Lambda_D(q)=\left\{(q^{D-j\tau}f^{[j]}(\xi))_{j=0}^D:
 f\in\mathbb Z[T],\ \deg f\le D\right\}.
$$

Its covolume in ordinary coefficient coordinates is exactly $q^{-\varepsilon D(D+1)/2}$: the divided-jet translation is triangular with diagonal one. If $D+1$ independent polynomials have normalized jet sup norms at most $1/(2(D+1))$, they exclude every reduced fraction with denominator $q$ and error at most $q^{-\tau}$, with no coefficient cap. Indeed all would otherwise vanish at the rational point by Taylor and integrality, contradicting full rank. Unlike the strict-height cube, this box has growing inverse covolume. But volume only ensures some lattice vectors, not a full-rank packet.

### 4.1 Exact symmetric lattice and all successive minima

There is a strong restriction on trying to obtain that full-rank packet using only the tensor powers of the same rank-two comparison. Set

$$
\Lambda_1(q)=\{(q(a+b\xi),q^{1-\tau}b):a,b\in\mathbb Z\}.
$$

Then $\Lambda_D(q)$ is exactly the symmetric **quotient** lattice generated by products of degree-one homogeneous coefficient pairs from $\Lambda_1(q)$. This follows from multiplying the homogeneous linear forms $qX$ and $q\xi X+q^{1-\tau}Y$. The products for $1,T,\ldots,T^D$ give the full jet image lattice, not just a sublattice with unknown saturation.

For a homogeneous binary polynomial $\sum_j c_jX^{D-j}Y^j$, use the tensor quotient Hilbert norm

$$
\|c\|_S^2=\sum_{j=0}^D |c_j|^2/\binom Dj .
$$

Equivalently symmetrize the elementary tensors inside the tensor-product Euclidean inner product: the monomial of weight $j$ maps to the average of its distinct words and has squared norm $1/\binom Dj$. In particular $\|c\|_\infty\le2^{D/2}\|c\|_S$ and $\|c\|_S\le\sqrt{D+1}\|c\|_\infty$.

**Theorem 2 (rank-two symmetric minima).** For any full-rank lattice $L\subset\mathbb R^2$ with Euclidean successive minima $s_1\le s_2$, the successive minima $\mu_1,\ldots,\mu_{D+1}$ of its symmetric quotient lattice in the above norm satisfy, for $0\le j\le D$,

$$
2^{-D}s_1^{D-j}s_2^j
\le \mu_{j+1}\le (3/2)^{D/2}s_1^{D-j}s_2^j.
$$

**Proof.** Choose a shortest nonzero vector $b_1$; it is primitive and hence extends to a lattice basis. Reduce the other basis vector $b_2$ by integer multiples of $b_1$ so its projection on $b_1$ has absolute length at most $|b_1|/2$. Since $|b_2|\ge|b_1|$, the angle has absolute cosine at most $1/2$. Moreover $|b_2|=s_2$: any independent vector with second basis coefficient of absolute value at least two has perpendicular length at least $2|b_2|\sin\theta\ge\sqrt3|b_2|$, and one with second coefficient $\pm1$ has length at least $|b_2|$ by the projection reduction. Write the basis matrix as $E\,\mathrm{diag}(s_1,s_2)$ where $E$ has unit columns; its singular values lie in $[1/\sqrt2,\sqrt{3/2}]$ from the two-by-two Gram matrix. On the tensor Hilbert space its $D$-fold tensor operator has singular values between $2^{-D/2}$ and $(3/2)^{D/2}$, hence the same norm bounds on the invariant symmetric image.

For a polynomial with integer coordinates $z_i$ in the basis of products $b_1^{D-i}b_2^i$, diagonal scaling before applying $E$ has squared norm $\sum_i z_i^2 (s_1^{D-i}s_2^i)^2/\binom Di$. Among $j+1$ linearly independent integer coordinate vectors at least one has a nonzero coordinate of index at least $j$. Monotonicity of $s_1^{D-i}s_2^i$ and $\binom Di\le2^D$ yield a lower norm bound after applying $E$ of $2^{-D}s_1^{D-j}s_2^j$. For the upper bound choose the first $j+1$ monomial products; their norms are at most $(3/2)^{D/2}s_1^{D-j}s_2^j$. The products from an integral basis generate the symmetric quotient lattice because the inverse basis change is integral. This proves the claim for every successive minimum.

**Consequences.** In the same-sample jet lattice all successive minima, not only the covolume, are controlled by the original two minima. In particular

$$
2^{-D}s_2(q)^D\le\mu_{D+1}(q)\le(3/2)^{D/2}s_2(q)^D.
$$

For fixed $D$, a power-saving upper packet in the full degree $D$ jet lattice is equivalent, up to explicit constants and dividing the power saving by $D$, to a power-saving upper bound on $s_2(q)$ in rank two. For example, a sup-norm packet bounded by $q^{-\gamma}$ gives $s_2(q)\le 2(D+1)^{1/(2D)}q^{-\gamma/D}$. Conversely $s_2(q)\le C q^{-\gamma}$ gives a full packet with sup norm at most $3^{D/2} C^D q^{-D\gamma}$.

Once $s_2(q)\le1/2$, two independent degree-one forms satisfy $|a+b\xi|\le(2q)^{-1}$ and $|b|\le q^{1+\varepsilon}/2$, yielding the all-height rank-two determinant separation of our previous note. A provable and effective cutoff for the above power-saving packet would therefore solve the effective exponent-two target (for any specified tolerance).

This equivalence is a restriction on constructions that only change to higher symmetric powers of the same comparison. It does not rule out constructing a full-rank packet through genuinely independent cohomological data, auxiliary period variables, or a degree-growing argument in which explicit constants must be retained.

## 5. Why relation decidability and numerical access are insufficient

The recent Goel preprint [2612.01785v1](https://hexagonmath.org/2612.01785v1), Theorems 1.2–1.3, claims effective computation of relation ideals for ordinary periods and a bound of shape $-\log|P(\mathbf p)|\le B^C$ for nonzero polynomial values. Its discussion explicitly distinguishes polynomial dependence on log-height from a power-law bound on the polynomial value. We have not audited its global proof and use neither theorem unconditionally here. Even accepting the claims, fixed nonzero minors can be certified but varying-height lower bounds cannot be read as linear in $\log H$. In Theorem 1 a superlinear log-height tilt loss would give a detection budget growing relative to $D\log q$; simply increasing $D$ does not remove that ratio.

Here is a stronger computational obstruction specific to the curve-period field, extending the earlier oracle-only example. It uses the pinned qualitative irrationality theorem for $\pi$, or just its asserted application, as external input.

**Theorem 3 (numerical-presentation nonuniformity).** There is a uniformly computable family of real transcendental numbers in $\mathbb Q(\pi)$ all having irrationality exponent two, with uniformly decidable polynomial relations over the algebraic numbers and uniformly decidable signs of real algebraic-coefficient polynomial values, for which no uniform algorithm on those numerical program descriptions can return positive rational constants for the exponent-three irrationality bound.

**Proof.** Let $a_j$ be the continued fraction digits of $\pi$ and $p_t/q_t$ its convergents. These digits are computable by certified enclosures because $\pi$ is irrational. The denominators are unbounded and nondecreasing, strictly increasing after the initial possible tie. Given a machine index $e$, use the digits of $\pi$ unchanged until its machine halts; if it halts at step $t\ge1$ (count zero-step halting as step one), replace digit $a_{t+1}$ by $2q_t^2+1$, leaving every later digit unchanged. The digit with index $j$ can be found by simulating for $j$ steps and computing a finite prefix of the base continued fraction. Convergent error bounds give uniformly terminating numerical enclosures.

Each resulting number $\xi_e$ is either $\pi$ or a finite prefix replacement of it, hence a nonsingular rational fractional-linear function of $\pi$ (apply the inverse of the original finite continued-fraction prefix to recover the common tail, then the new prefix). Thus it is real transcendental, belongs to the curve-period field, and has exponent two by the pinned theorem. Equivalently a fixed finite change of continued fraction prefix preserves the exponent. In one variable its algebraic-coefficient relation ideal is zero, uniformly in $e$; exact zero-polynomial tests and certified approximations decide the sign of real polynomial values. The same holds for the field generated by named rational expressions in this one variable with supplied nonzero denominators.

If the machine halts at step $t$, the preceding unchanged convergent has error strictly below $1/((2q_t^2+1)q_t^2)<q_t^{-4}$. Suppose a uniform algorithm given the numerical program for $\xi_e$ (even with its trivial relation/sign algorithms) returned rational $c_e>0$ such that all integer fractions satisfy $|\xi_e-p/q|\ge c_e q^{-3}$. Compute an index $T$ with $q_T>1/c_e$ and $T$ beyond the initial denominator tie. Halting at any $t\ge T$ would contradict the alleged bound. Simulate the machine through $T$; if it has not halted, conclude that it never halts. This decides the halting problem, a contradiction. No merely approximate real-oracle restriction is used: the algorithm may read the numerical program text.

**Scope.** This is not a disproof of effectivity from an exact algebraic-geometric period presentation. For each $e$ such a rational expression in $\pi$ exists, but its explicit coefficients cannot in general be supplied uniformly from the numerical index: they depend on the halting event. It also does not claim undecidability of equality for geometric period inputs. It proves that decidability of scalar polynomial relations, computability, and qualitative exponent two, even together and within this field, cannot replace the required effective geometric height control.

## 6. Independent audit and obligations

* The lower detection proof uses the nonzero integer constant of $g$ after removing zero roots. Counting roots near $t$ without removing zeros at the origin would be invalid. The reciprocal estimate uses only distances to the far roots and works even at multiple roots or when $Q$ is constant. The transfer uses the inverse chart and the actual two-sided slope size.
* Hermite nondegeneracy is computed by a unit-triangular monic basis, not assumed from nominally different charts; determinant exponent and coefficient inverse bounds hold over complex slopes as well as real. They are lower tests, not upper constructions.
* The fixed-degree no-go uses the strict exponent margin, with $H=q^\kappa$ in the pinned theorem, and is not effective. It does not exclude a construction conditional on a bad sample that leads to a contradiction or at growing degrees.
* The symmetric lattice uses the quotient Hilbert norm, with binomial factors explicit; it is not confused with the invariant word-sum integral convention of the flag note. The Gauss basis argument verifies both lengths, not just the first minimum. The constants are degree dependent, so no uniform claim for unbounded degree without accounting for them is made.
* The computability construction alters one digit only, uses the unchanged convergent immediately preceding it, and requires no effective period presentation from a machine index. The halting-time dependence is crucial; the example cannot refute the actual exact-input target.
* The fast [exact checker](../../../scripts/check_low_jet_comparisons.py) checks the confluent determinant against direct elimination, the translated near/far reciprocal identity on factored test polynomials, symmetric lattice multiplication identities, Gauss basis/Gram bounds and two-dimensional lattice minima on exact small examples, and the late-digit continued-fraction error identity using rational finite tails. Finite checks supplement the proofs, not the outstanding arithmetic estimates. Internal rederivation/adversarial audit only; no external referee or formal proof certification.

**Priority.** The precise constructive challenge is now an effective full-rank upper packet in the normalized jet lattice (or a strict-height packet conditional on a single exceptionally good approximation), extracted from additional independent period data, not from fixed chart invertibility or same-comparison tensor powers. The source's one-block lower detection can be made explicit; neither it nor the independent comparison determinant furnishes that upper packet. A fixed-input effectively bounded second minimum remains the principal target.
