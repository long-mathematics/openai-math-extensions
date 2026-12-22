# A single-sample tensor flag theorem

22 December 2026 · Research note for Christopher D. Long.

**Status:** proved algebraic identities and an exact integral compression theorem, with separate finite checks. These do not establish effective irrationality measures for transcendental curve periods. This follows the [rank-two and Veronese reduction](effective-curve-period-rank-two.md); no numbered paper is changed. No priority claim for the divided-power/Cartan-component identities is made. The source of the isolated-solution difficulty is [KeyData.Unbounded.spaced](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Key.lean#L257-L279), which takes arbitrarily many samples at prescribed separated scales from an unbounded family. Its premises do not follow from one large exceptional fraction. Here we determine precisely what tensor flags one fraction does supply.

## 1. Unimodular completion and an exact triangular chart

Let $p,q$ be coprime integers, $q>0$, and $\xi$ real. Choose integers $b,s$ with $qs-pb=1$ and $|b|\le q/2$; solve the congruence for $b$ and choose a centered representative (when $q=1$ take $b=0,s=1$). Define

$$
X=\begin{pmatrix}q&b\\p&s\end{pmatrix},\quad
A_\xi=\begin{pmatrix}1&0\\-\xi&1\end{pmatrix},\quad
S_q=\begin{pmatrix}q^{-1}&0\\0&q\end{pmatrix}.
$$

The matrix $X$ and its inverse are integral at every finite place. With $t=b/q$ and $u=q(p-q\xi)$ one has the exact factorization

$$
S_q A_\xi X=\begin{pmatrix}1&0\\u&1\end{pmatrix}
             \begin{pmatrix}1&t\\0&1\end{pmatrix}=L(u)U(t).
$$

Indeed the lower right entry is $q(s-b\xi)=1+tu$. In particular, a fraction with $|\xi-p/q|\le q^{-2-\varepsilon}$ yields $|u|\le q^{-\varepsilon}$. The rational shear $t$ is bounded by $1/2$ but may have denominator $q$. No assertion that its inverse is uniformly integral after scaling by $S_q$ is made. One must not use $S_q$ as an integral change of coordinates at primes dividing $q$.

## 2. All exterior minors of one tensor flag

Use the rank $m+1$ divided tensor lattice $D_m=(\mathbb Z^2)^{\otimes m,\mathfrak S_m}$: its basis $e_j$, $0\le j\le m$, consists of the sums of distinct words of weight $j$ (number of second basis vectors). In particular no division by a factorial is used. Write $\Gamma_m(g)$ for the action of a two-by-two matrix $g$ on this lattice or its scalar extension. The pure tensor of $(q,p)$ has coordinates $(q^{m-j}p^j)_{j=0}^m$ in this basis. For $g\in\mathrm{SL}_2(\mathbb Z)$, both the induced action and its inverse are integral.

For $1\le r\le m$ define $K=r(m-r+1)$ and take the first $r$ columns of $\Gamma_m(X)$, with Plücker coordinate $W_I(X)$ indexed by an increasing set $I=(i_0<\cdots<i_{r-1})$ from $\{0,\ldots,m\}$. Let

$$
D_I=\sum_{a=0}^{r-1}i_a-\frac{r(r-1)}2,\qquad
V_I=\frac{\prod_{a<b}(i_b-i_a)}{\prod_{j=0}^{r-1}j!}.
$$

Here $0\le D_I\le K$ and $V_I$ is a positive integer.

**Theorem 1 (exact single-sample flag).** The following three simultaneous identities hold for every $I$:

$$
\begin{aligned}
W_I(X)&=V_I q^{K-D_I}p^{D_I},\\
W_I(A_\xi X)&=V_I q^{K-D_I}(p-q\xi)^{D_I},\\
W_I(S_q A_\xi X)&=V_I u^{D_I}.
\end{aligned}
$$

Proof. The first $r$ columns of an upper unitriangular matrix preserve the initial coordinate flag and its wedge generator. The matrix $\Gamma_m(U(t))$ is upper unitriangular in the stated basis. The entries of $\Gamma_m(L(u))$ in row $i$, column $j$ are $\binom ij u^{i-j}$ for $i\ge j$, and zero otherwise, by counting the word choices giving a fixed output word. Thus the minor of the first $r$ columns on rows $I$ equals $u^{D_I}$ times the determinant of the polynomials $\binom ij$ evaluated at the $i_a$. These polynomials have degrees $j$ and leading coefficients $1/j!$, so the determinant is exactly the Vandermonde quotient $V_I$; this also proves integrality and positivity. Factoring out powers is valid first for $u\ne0$, and the identity extends to $u=0$ as a polynomial identity. Undoing $S_q$ multiplies each minor by $q^{rm-2\sum i_a}$, giving the second formula. Setting $\xi=0$ gives the first. This argument checks all minors, not only a specially selected minor.

The first and last consecutive row sets have $D_I=0,K$ respectively and $V_I=1$. Hence a single bad approximation yields the **exact** extremal normalized minor $u^K$ with size at most $q^{-\varepsilon K}$. Choosing middle exterior rank maximizes $K=\lfloor(m+1)^2/4\rfloor$. This amplifies the logarithmic tilt quadratically in tensor degree. The rational flag height also grows as the $K$th power of the original height, so this amplification by itself does not improve the normalized separation exponent. There is no claim of new independent solutions: the source of the large tilt remains a single vector.

The rational flag is primitive: its coordinates are integers and include $q^K,p^K$, whose gcd is one. If $h=\max(|p|,q)$ and $C=\max_I V_I$, its exact height $H_W$ satisfies $h^K\le H_W\le C h^K$. For example, $C\le r!2^{mr}$ follows from the determinant expansion with each binomial entry at most $2^m$. All overhead constants are independent of the fraction. The unscaled period-chart ratios also have exact values $W_I(A_\xi X)/W_{I_0}(A_\xi X)=V_I(p/q-\xi)^{D_I}$, where $I_0=(0,\ldots,r-1)$.

## 3. Exact compression and finite-place saturation

Although the full exterior space has dimension $\binom{m+1}{r}$, the arithmetic data of these flags live in a much smaller representation. Define

$$
T_{m,r}:D_K\longrightarrow \bigwedge^rD_m,\qquad
T_{m,r}(e_d)=\sum_{I:D_I=d}V_I e_I.
$$

**Theorem 2 (integral Cartan compression).** This map is injective, and its rational scalar extension intertwines the $\mathrm{SL}_2$ actions. Its image is exactly the rational span of all flags in Theorem 1. In particular this span has dimension $K+1$. If $g_d=\gcd_{I:D_I=d}V_I$, its saturated integral lattice has basis $T_{m,r}(e_d)/g_d$, and the index of the image lattice in its saturation is exactly $\prod_{d=0}^K g_d$. Moreover

$$
g_d\mid\binom Kd.
$$

Proof. Every integer $d$ in $[0,K]$ occurs: write $d=ra+v$, $0\le v<r$, and set $i_j=j+a+\mathbf 1_{j\ge r-v}$. When $d=K$, use $a=m-r+1,v=0$. The row indices are admissible in all cases. The supports of the displayed vectors are therefore nonempty and disjoint, proving injectivity and the saturation/index formulas by taking primitive generators of each coordinate block. Theorem 1 gives $W(X)=T_{m,r}((q,p)^{\otimes K})$. The formula holds for any nonzero rational first column with a rational determinant-one completion: the upper-unitriangular change of completion preserves the wedge. For $q=0$ use the polynomial identity or directly the lower coordinate flag. The pure powers of rational vectors span $D_K\otimes\mathbb Q$ by a Vandermonde evaluation at $K+1$ distinct rational slopes. Acting by a rational determinant-one matrix and comparing completions proves the intertwining identity on that spanning set. In particular the intertwiner identity is also an identity of integer matrices for integral group elements.

To prove the divisibility claim, apply the integral upper unipotent $U(1)$. The vector $T_{m,r}(e_d)$ is divisible by $g_d$ in the exterior lattice, so its transform remains divisible by $g_d$. By intertwining, the first Plücker coordinate of the transform equals $\binom Kd$ (the coefficient of $e_0$ in $\Gamma_K(U(1))e_d$, since $V_{I_0}=1$). This proves the divisibility. Thus the saturation defect is supported only at primes at most $K$, with computable valuations bounded by those of the binomial coefficients. In particular $g_0=g_K=1$; the pure rational flags are primitive even where the map is not saturated on arbitrary tensors.

**Mixed tensor products.** More generally, for a finite collection $(m_\nu,r_\nu)$ applied to the same first column, form the tensor product of the flag vectors. Put $K_*=\sum_\nu K_\nu$. Its coordinates are products of the $V_{I_\nu}$ times $q^{K_*-D}p^D$ for $D=\sum_\nu D_{I_\nu}$. Every $0\le D\le K_*$ occurs, and the same proof yields an integral injective intertwiner from $D_{K_*}$ with disjoint support blocks. Again each block gcd divides $\binom{K_*}{D}$ by the upper-unipotent argument. Thus products of these flags from one fraction do not multiply the effective dimension; the span is exactly $K_*+1$, not the product of the dimensions. This assertion is restricted to the stated osculating flags and their products; it is not a statement about arbitrary auxiliary tensors in the period problem.

## 4. The small-normal obstruction after compression

Let $\ell=(\ell_I)$ be an integral linear equation on the exterior coordinates of the rational flag. Its restriction to the pure family is the polynomial

$$
P_\ell(T)=\sum_I\ell_I V_I T^{D_I}.
$$

There are universal relations with $P_\ell=0$, arising from the repeated degrees; these are always satisfied, with no arithmetic information about the fraction. A height-separation theorem must produce a normal with $P_\ell\ne0$, not merely a nonzero exterior-space normal.

Put $M=\max_{0\le d\le K}\sum_{I:D_I=d}V_I$. If $P_\ell\ne0$ and $\ell$ annihilates the rational flag, then $P_\ell(p/q)=0$. The rational-root theorem from the previous note gives $H(P_\ell)\ge h$, whereas $H(P_\ell)\le M\|\ell\|_\infty$. Therefore

$$
\|\ell\|_\infty\ge h/M\ge H_W^{1/K}/(M C^{1/K}).
$$

The exponent $1/K$ is sharp up to fixed degree constants: take the row sets $I_0$ and $I_1=(0,\ldots,r-2,r)$. They have weights $(0,1)$ and Vandermonde factors $1,r$ respectively. The coefficients $-rp,q$ on these coordinates give the polynomial $r(qT-p)$ and have height at most $rh$. This explicit equation is nonuniversal. The same lower-bound argument works for mixed products with the corresponding support-block masses; a degree-one coordinate exists by changing just one factor, giving a matching exponent up to a fixed constant.

The strongest next target is consequently an effective single-solution estimate on the **compressed** rational module which produces a nonuniversal normal with height strictly below $H_W^{1/K}/(M C^{1/K})$ (or below a sufficiently smaller power of $H_W$ after a computable cutoff). Merely increasing tensor rank or counting universal flag relations cannot supply it. The formulas give a normalized packet of known integral size, explicit finite-place saturation factors and nonzero extremal minors for a finite-scale arithmetic tensor argument. They do not prove that argument.

## 5. Audit and research implications

* The exact division in the unimodular completion was checked including $q=1$, negative numerator and residue choices. The period comparison has determinant one; the diagonal scaling is not treated as integral at primes dividing the denominator.
* The word-sum divided-power convention is essential. In the usual symmetric quotient basis binomial factors move; importing formulas from one lattice to another without tracking those factors would spoil the integral comparison. The exterior minor computation was rederived from the polynomial Vandermonde determinant, and independently checked by rational elimination.
* The compression is of the actual family of flags from a fixed first column, not all exterior tensors or all comparison matrices. The image lattice and its saturation are distinguished, and the divisibility proof avoids any claim that the highest-weight integral copy is automatically saturated.
* The [checker](../../../scripts/check_single_sample_flags.py) tests 1,440 exact flag-minor identities across 126 packets at degrees 1–6, direct expansion of individual words, unimodularity, the full matrix comparison identity, and 30 separate intertwiner equalities on upper, lower and mixed generators. All tests use Python rational/integer arithmetic. These finite tests do not prove an all-degree theorem without the accompanying derivations, and do not test the missing arithmetic-tensor separation estimate.
* The one-sample construction avoids having to posit multiple bad rational fractions. It also rigorously identifies a limitation of that strategy: even arbitrarily many such exterior powers and their tensor products remain one highest-weight Veronese family. A proof based merely on separated copies of those rational flags would still not justify the distinct-sample premise of the pinned key proof. A genuinely new comparison across auxiliary period charts, or a direct finite-scale obstruction on the compressed family, is needed.

Next: formulate one finite-scale tensor inequality with the period packet size, real comparison norms, explicit denominator primes and compression index retained; prove the inequality for the single normalized shear $L(u)$ in the logarithmic case first. The effective single-solution separation theorem, and thus effective exponent two for general curve periods, remain open. The analysis is AI-generated, internally adversarially checked, and not independently refereed or formally verified.
