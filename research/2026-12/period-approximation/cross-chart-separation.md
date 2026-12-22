# Cross-chart single-solution separation: exact obstructions and logarithmic packets

22 December 2026 · Research continuation for Christopher D. Long.

**Status.** Three elementary, proved quantitative results: rational and fixed algebraic chart compression; a sufficient single-vector jet certificate; and explicit, full-rank logarithmic Padé packets with a parameter-dependent exponent. The logarithmic estimates use classical Legendre Padé identities, not a new irrationality-measure record. The general effective single-solution arithmetic-tensor theorem, including exponent two for any fixed transcendental logarithm, remains unresolved. This note builds on [the one-sample flag theorem](single-sample-flags.md) and [the rank-two reduction](effective-curve-period-rank-two.md). No numbered manuscript is changed.

## 1. Fixed cross-charts: resultant bounds, not extra samples

Write $h=\max(q,|p|)$ for a primitive integer pair $(q,p)$ with $q>0$. Let $(F_i,G_i)$ be pairs of integral homogeneous binary forms of degree $d_i\ge1$ with nonzero homogeneous resultant $R_i$, for $1\le i\le s$. Put $D=\sum_i d_i$. Define the tensor

$$
Z(q,p)=\bigotimes_{i=1}^s (F_i(q,p),G_i(q,p)).
$$

These charts may be different nonlinear rational maps; we do not assume that they are all linear changes of one basis. Higher tensor powers are allowed by repeating factors. The packet is nonzero, since the forms have no common projective zero.

**Theorem 1 (fixed rational cross-chart obstruction).** Let $c_i$ be the positive gcd of the two entries of factor $i$. Then $c_i\mid |R_i|$. The content of the tensor is precisely $\prod_i c_i$. With $Z_0=Z/\prod_i c_i$ and $H_Z=\|Z_0\|_\infty$, there are positive explicitly computable constants $C_-,C_+$ depending only on the charts with

$$
C_- h^D\le H_Z\le C_+ h^D.
$$

There is an integral matrix $M$ with $D+1$ columns satisfying $Z(q,p)=M(q^D,q^{D-1}p,\ldots,p^D)^t$. Its rational span has dimension exactly $\mathrm{rank}(M)$, hence at most $D+1$. Set $M_*=\max_j\sum_k |M_{kj}|$. Any integral normal $\ell$ with $\ell^t Z_0=0$ and $\ell^t M\ne0$ obeys

$$
\|\ell\|_\infty \ge h/M_*
\ge H_Z^{1/D}/(M_* C_+^{1/D}).
$$

Thus arbitrary numbers of fixed rational cross-charts on the same sample cannot produce a nonuniversal hyperplane below the compressed height barrier. More generally even for a chart chosen depending on the sample, the pointwise inequality $M_*\|\ell\|_\infty\ge h$ holds, with the actual coefficient cost $M_*$ retained. A small normal purchased through a large chart is not a height saving unless the product is small.

**Proof.** For a pair of degree $d$, let $S$ be the maximum absolute value of its coefficients (at least one). The integral Sylvester map from pairs of homogeneous forms of degree $d-1$ to forms of degree $2d-1$, $(A,B)\mapsto AF+BG$, has determinant $R$ up to sign. Its adjugate gives integer identities

$$
AF+BG=R'X^{2d-1},\qquad A'F+B'G=R'Y^{2d-1},
$$

where $R'$ denotes the signed determinant. The sum of coefficient absolute values of either solution pair is at most $J=2d(2d-1)!S^{2d-1}$. Evaluation at $(q,p)$ shows that the gcd divides both $R'q^{2d-1}$ and $R'p^{2d-1}$, hence divides $|R|$. Choosing the larger coordinate gives $\max(|F(q,p)|,|G(q,p)|)\ge |R|h^d/J$. After division by content this is at least $h^d/J$; the upper bound $(d+1)Sh^d$ follows by termwise estimation. The tensor sup norm is the product of the factor sup norms. At every prime the minimum valuation among tensor entries is the sum of the minimum valuations in the factors (with valuation of zero interpreted as infinity). This proves the content identity and permits $C_-=\prod_i J_i^{-1}$ and $C_+=\prod_i (d_i+1)S_i$.

Multiplication of the binary forms gives exactly the matrix $M$. The rational Veronese vectors span all $D+1$ coordinates by a Vandermonde argument on $D+1$ distinct slopes, and dividing by nonzero content does not change the rational span. The annihilator restricts to the nonzero integer polynomial with coefficient row $\ell^tM$ and root $p/q$. The rational-root height bound in the rank-two note, including a possible initial power of the variable, gives height at least $h$. The bound by $M_*\|\ell\|_\infty$ proves the assertion. No independence of the columns of $M$ is assumed.

**Fixed algebraic coefficients.** If the homogeneous coordinates instead have coefficients in a supplied number field, write each coefficient in a fixed rational basis and clear a common denominator. The resulting integer matrices $M_1,\ldots,M_e$ encode the basis components (the basis need not be integral). For an integer normal whose restricted polynomial over the field is nonzero, at least one component polynomial is nonzero and vanishes at the rational slope, since the basis is linearly independent over the rationals. Thus the same pointwise bound holds with $M_*=\max_{a,j}\sum_k |(M_a)_{kj}|$. It does not require a field norm raising the exponent to the field degree. This extension asserts a coordinate-coefficient height barrier, not an archimedean-only height bound on algebraic normals with uncontrolled conjugates.

**Actual slope defects.** For a nonconstant rational chart $f(T)=G(1,T)/F(1,T)$, if the target $\xi$ is transcendental, then $F(1,\xi)\ne0$ and $f'(\xi)\ne0$ (the nonzero rational derivative numerator cannot vanish there). On a neighborhood of $\xi$, the mean value theorem bounds $|f(t)-f(\xi)|$ above and below by positive multiples of $|t-\xi|$; with certified enclosures and a transcendence promise these constants can be computed by interval refinement. For $t=p/q$ there, the reduced image denominator is comparable to $q^d$ by the content bound and the nonvanishing of $F(1,\xi)$. Therefore the normalized defect in the image chart is comparable to $q^{2d}|p/q-\xi|$. It supplies no automatic gain over degree one. For algebraic targets ramification must be checked separately. These statements only concern fixed rational substitutions; a genuine independent period comparison is not claimed to factor through such a chart.

## 2. Finite-scale tensor jet certificate

The preceding obstruction suggests using jets of a newly constructed auxiliary polynomial, rather than merely taking its coefficient equation on a predetermined cross-chart. Here is an explicit sufficient condition at one denominator scale.

**Proposition 2.** Fix rational $\varepsilon>0$, integer $D\ge1$, $q\ge2$ and real $\xi$. Suppose a nonzero integer polynomial $P$ of degree at most $D$ satisfies $H(P)<q$ and

$$
|P^{(j)}(\xi)/j!|\le\frac{q^{-D+j(2+\varepsilon)}}{2(D+1)}
\quad(0\le j\le D).
$$

Then no reduced fraction of denominator $q$ satisfies $|p/q-\xi|\le q^{-2-\varepsilon}$.

Indeed, Taylor's identity gives $|q^D P(p/q)|\le1/2$. The evaluated homogeneous polynomial is integral, so it is zero. Since $q$ divides the leading nonzero coefficient of a polynomial with reduced root $p/q$, this contradicts $0<H(P)<q$. The argument uses one solution, and has no hypothesis about other denominators.

If $H(P)\le q^\kappa$ for fixed $0\le\kappa<1$ and $|\xi|\le B$ with $B\ge1$, then every divided derivative is bounded by

$$
|P^{(j)}(\xi)/j!|\le (D+1)2^D B^D q^\kappa.
$$

Consequently for every index with $j(2+\varepsilon)>D+\kappa$, the required jet bound holds automatically for

$$
q\ge [2(D+1)^2 2^D B^D]^{1/(j(2+\varepsilon)-D-\kappa)}.
$$

Only indices $j\le (D+\kappa)/(2+\varepsilon)$ require nontrivial auxiliary period estimates. Equality at the boundary is not automatic. This gives an entirely finite single-scale target for an arithmetic tensor construction: keep a strict coefficient-height margin while constructing the low jets with the specified decays. Neither Proposition 2 nor the qualitative subspace theorem constructs those polynomials. The certificate is sufficient, not asserted necessary; it could also be applied only to scales admitting a hypothetical exceptional sample. **Subsequent audit:** [the low-jet continuation](low-jet-comparison-audit.md) proves that the pinned qualitative polynomial-approximation theorem precludes a uniform such fixed-degree, strict-height construction at all sufficiently large ordinary scales. The implication remains valid as a contradiction device conditional on a bad sample; the alternative full-rank jet packet has no strict coefficient cap.

## 3. Positive test case: adjacent logarithmic Padé forms

Let $a\ge1$ be an integer and $\xi_a=\log((a+1)/a)$. Define

$$
P_n(x)=\frac1{n!}\frac{d^n}{dx^n}[x^n(1-x)^n],\qquad
I_n=\int_0^1\frac{[x(1-x)]^n}{(a+x)^{n+1}}\,dx.
$$

The construction below is a classical Padé construction (see T. Rivoal, [Simultaneous approximations to exponential and logarithm](https://rivoal.perso.math.cnrs.fr/articles/explog.pdf), on the Legendre denominators). We include a self-contained proof to fix the constants. It is a benchmark of the adjacent independent-form mechanism in the rank-two note; we do not claim novelty of the special-function estimates.

Let $d_n=\mathrm{lcm}(1,\ldots,n)$ and $d_0=1$. By $n$ integrations by parts, with all boundary terms vanishing,

$$
I_n=\int_0^1\frac{P_n(x)}{a+x}\,dx=A_n\xi_a-\beta_n,
\qquad A_n=P_n(-a)>0.
$$

Here $(P_n(x)-A_n)/(x+a)$ has integer coefficients and degree at most $n-1$, so its integral is $-\beta_n$ with $d_n\beta_n$ integral (for $n=0$, $\beta_0=0$). Put $u_n=d_n A_n$, $v_n=d_n\beta_n$ and $L_n=u_n\xi_a-v_n=d_n I_n$.

By differentiating the product using Leibniz,
$A_n=\sum_{k=0}^n\binom nk^2 a^k(a+1)^{n-k}$.
Define

$$
T=(\sqrt{a}+\sqrt{a+1})^2,\qquad R=T/4>1,\qquad U=4T.
$$

The binomial theorem applied to the sum of square roots of the summands gives $A_n\le T^n$; the largest value of $x(1-x)/(a+x)$ on $[0,1]$ is $1/T$ (differentiate, obtaining the maximizer $x=\sqrt{a(a+1)}-a$). Thus $0<I_n\le \xi_a T^{-n}$.

For completeness $d_n\le4^n$. For even $n=2m$, each prime power at most $2m$ and greater than $m$ contributes its missing prime factor to $\binom{2m}{m}$ by the factorial valuation formula; for odd $n=2m+1$ the same holds for powers greater than $m+1$ with $\binom{2m+1}{m}$. At most one new power per prime lies in the indicated interval. Thus $d_{2m}\mid d_m\binom{2m}m$ and $d_{2m+1}\mid d_{m+1}\binom{2m+1}m$. Induct using $\binom{2m}m\le2^{2m}$ and $\binom{2m+1}m\le2^{2m}$ (the two central terms are equal), with bases $d_0=d_1=1$.

It follows that

$$
0<L_n\le R^{-n},\qquad 0<u_n\le U^n,
$$

since $\xi_a<1$. Crucially $I_{n+1}<I_n$ and $A_{n+1}>A_n$: the first follows pointwise from the integral multiplier less than one, and the second from the binomial-squared formula comparing $k=0,\ldots,n$ at successive degrees (each factor $a+1>1$). Therefore

$$
v_n/u_n=\xi_a-I_n/A_n
$$

is strictly increasing, proving that adjacent integer pairs are independent. Multiplying by $d_n$ does not affect this determinant nonvanishing.

**Exact exterior product and finite-place cost.** In fact the adjacent determinant is independent of $a$:

$$
A_n\beta_{n+1}-A_{n+1}\beta_n=\frac{2}{n+1},\qquad
u_nv_{n+1}-u_{n+1}v_n=\frac{2d_nd_{n+1}}{n+1}.
$$

Here is a second proof of independence that also computes the lattice index. Write $C_{n,k}=\binom nk\binom{n+k}k$ (zero outside its range). Expansion gives $A_n=\sum_k C_{n,k}a^k$. The identity

$$
(n+1)C_{n+1,k}=(2n+1)(C_{n,k}+2C_{n,k-1})-nC_{n-1,k}
$$

for $n\ge1$ follows by using the three ratios to $C_{n,k}$, respectively $(n+1+k)/(n+1-k)$, $k^2/((n+k)(n-k+1))$ for the preceding coefficient, and $(n-k)/(n+k)$ for the preceding degree; the new leading coefficient at $k=n+1$ follows from the central-binomial ratio. It yields the recurrence $(n+1)A_{n+1}=(2n+1)(2a+1)A_n-nA_{n-1}$. As a polynomial identity with $a=-x$, it also gives the corresponding recurrence for $P_n(x)$. Integrating against $(a+x)^{-1}$, its factor $1-2x$ becomes $2a+1$ with an extra term $-2\int_0^1P_n(x)\,dx=0$ for $n\ge1$ by the derivative definition and endpoint zeros. Therefore $I_n$ and then $\beta_n$ satisfy the same recurrence. The adjacent determinant is multiplied by $n/(n+1)$ at each step; its initial value is $2$ by $A_0=1,\beta_0=0,\beta_1=2$.

The index of the two-row packet lattice in the integer plane is exactly $2d_nd_{n+1}/(n+1)$ (an integer since $n+1$ divides $d_{n+1}$). Its prime support is contained in primes at most $\max(2,n+1)$. This gives the exact top exterior coordinate, including every finite-place factor; no conjectural saturation statement is used. It identifies the logarithmic packet as a genuinely full-rank arithmetic tensor rather than two flag vectors from one sample.


**Theorem 3 (effective adjacent-form separation).** Put $\alpha=\log U/\log R=1+\log16/\log R$. For every integer $q\ge1$, take the least nonnegative $n$ with $R^n\ge2q$; exact algebraic comparisons at integer powers suffice. Both $L_n,L_{n+1}$ are at most $(2q)^{-1}$ and both coefficients $u_n,u_{n+1}$ are at most $U^2(2q)^\alpha$. For any integer $p$ at least one determinant $u_ip-v_iq$ for $i=n,n+1$ is a nonzero integer. Hence

$$
1\le u_i q|\xi_a-p/q|+qL_i
\le U^2(2q)^\alpha q|\xi_a-p/q|+1/2.
$$

In particular

$$
|\xi_a-p/q|\ge \frac{1}{2^{1+\alpha}U^2}\,q^{-2-\log16/\log R}.
$$

The positive real constant can be replaced by a smaller positive rational computed by enclosures. This is an unconditional all-height inequality, also proving irrationality of these logarithms directly. For any fixed tolerance $\varepsilon>0$, all integers $a\ge16^{\lceil1/\varepsilon\rceil}$ meet $\log16/\log R\le\varepsilon$ since $R>a$. Thus the target exponent $2+\varepsilon$ is achieved effectively on this varying-input family; it is **not** achieved for arbitrarily small tolerances at a fixed $a$. For the fixed logarithm case, a genuinely new estimate reducing this coefficient/error loss is still required.

The tensor interpretation uses two independently constructed integer rows and their nonzero exterior product, not extra copies of one exceptional vector. No choice of an isolated exceptional fraction is needed to obtain the two rows. The above proof works at all scales and is a concrete benchmark for what a successful effective full-rank packet must provide.

A tempting shortcut is to write, for fixed integer $b>1$ and arbitrary $N$,

$$
\log b=\sum_{a=N}^{bN-1}\log((a+1)/a).
$$

Even though each summand meets a given tolerance for $N$ large, separate irrationality bounds do not control their sum. Naively adding independent rational approximations uses products of their denominators; the determinant or full-rank small-form certificate for the sum is absent. Similarly taking a rational power of the argument to approach one introduces algebraic coefficients with uncontrolled field-stage costs. The fixed-rational-chart theorem does not forbid richer comparisons, but these substitutions alone do not prove the required fixed-input estimate.

## 4. Audit and next obligation

* The homogeneous resultant argument uses both coordinate identities, so prime cancellation at infinity or at denominator primes is covered. It requires nonzero resultant; a shared binary factor must be removed before using the height comparison. Content division does not create new rational directions. The algebraic extension uses rational-basis components, not a bound at a single embedding.
* Jet inequalities have a strict coefficient-height margin and include the constant term and every derivative. The high-jet cutoff uses strictly positive exponent slack; no assertion of necessity or a construction from mere computability is made.
* For the logarithmic packet, the integral, polynomial division and $d_n$ multiplier were rederived; the determinant uses strict monotonicity, not merely two nonzero forms. All scales use adjacent degrees, including $n=0$ in the identities. The factor $U^2$ accounts for rounding and the next degree. The estimate does not use the qualitative curve-period theorem or assume irrationality.
* The independent exact-arithmetic [checker](../../../scripts/check_cross_chart_separation.py) verifies Sylvester divisibility, tensor content and coefficient-map identities on small primitive projective pairs, Padé formulas by polynomial differentiation and division, positivity and explicit error bounds via rational log enclosures, and exact adjacent determinants and their finite-place factors. These finite checks supplement the proofs; they are not a proof of the missing arithmetic-tensor inequality.
* The original key proof ([pinned source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Key.lean#L257-L279)) still requires separated samples. Neither the chart compression nor the Padé benchmark justifies replacing that premise for arbitrary curve-period packets. Internal adversarial audit only; no external peer review or formal verification.

**Priority:** construct auxiliary polynomials for Proposition 2 with low-jet decay and a strict height margin from genuinely independent de Rham and Betti data; alternatively obtain two independent forms with coefficient/error exponent ratio tending to one for each fixed logarithm. Track chart-dependent coefficient cost, resultant factors, and number-field descent rather than treating more rational transformations as independent samples.
