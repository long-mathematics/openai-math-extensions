# A Galois shear on logarithmic interpolation jets

Put

$$
\xi=\log(1+\sqrt2),\qquad
b=(1+\sqrt2)^2=3+2\sqrt2.
$$

Then

$$
e^{2\xi}=b,\qquad
b^\tau=b^{-1},
$$

where $\tau$ is the nontrivial automorphism of $F=\mathbb Q(\sqrt2)$.

Under the scalar theorem of the October draft, one obtains

$$
\boxed{2\le\mu(\xi)\le4.}
$$

The scalar bound cannot be improved by powering this certificate: for every $N\ge1$,

$$
\mathbb Q(b^N)=\mathbb Q(\sqrt2),
\qquad b^{N\tau}=b^{-N}\ne b^N.
$$

Thus each powered certificate has degree two but only one compatible embedding. The draft’s certificate-rigidity theorem also excludes obtaining an improved scalar certificate by choosing a different algebraic exponential coefficient.

This makes the example a genuine test of non-scalar arithmetic.

## 2. A proved Galois-shear identity

The key calculation is best expressed in logarithmic jet coordinates.

Let $x_i=p_i/q_i$ be rational approximants to $\xi$, and write $c_{ji}=jx_i$. For a Laurent polynomial $P(Y,X_1,\ldots,X_m)$ with rational coefficients, define

$$
\mathcal J_jP(z,\mathbf u) =
P\left(
b^je^z,\,
c_{j1}+z+u_1,\ldots,c_{jm}+z+u_m
\right).
$$

Introduce the inversion operator

$$
(\mathcal IP)(Y,\mathbf X)=P(Y^{-1},\mathbf X).
$$

Then we have the exact identity

$$
\boxed{
\tau\bigl(\mathcal J_jP(z,\mathbf u)\bigr) =
\mathcal J_j(\mathcal IP)
\bigl(-z,\mathbf u+2z\mathbf1\bigr).
}
\qquad (1)
$$

Here $\tau$ acts on the algebraic coefficients, leaving the formal variables fixed.

**Proof.** The right-hand side is

$$
(\mathcal IP)\left(
b^je^{-z},\,
c_{j1}+z+u_1,\ldots,c_{jm}+z+u_m
\right),
$$

which equals

$$
P\left(
b^{-j}e^z,\,
c_{j1}+z+u_1,\ldots,c_{jm}+z+u_m
\right).
$$

This is exactly the Galois conjugate of the original jet. $\square$

The transformation

$$
\mathcal S:(z,\mathbf u)\mapsto
(-z,\mathbf u+2z\mathbf1)
$$

is an involution. Moreover, setting $v_i=u_i+z$ diagonalizes it:

$$
\mathcal S(z,\mathbf v)=(-z,\mathbf v).
$$

Thus the Galois action has a particularly simple representation after a linear change of formal coordinates.

## 3. Why Lombardo's determinant symmetry does not immediately apply

Lombardo's Lemma 4.7 exploits inversion of norm-one algebraic numbers by a Galois automorphism. His normalized determinant transforms into itself up to sign, giving a stronger arithmetic lower bound.

Our identity (1) shows why the corresponding conclusion does not follow automatically here.

Consider just one variable and the polynomial $P(Y,X)=YX$. At $j=1$, write $c=x_i$. The first logarithmic derivative after Galois conjugation is

$$
\left.\frac{\partial}{\partial z}
\tau(\mathcal J_1P)(z,0)\right|_{z=0} =
b^{-1}(c+1).
$$

But inverting the Laurent exponent without transforming the jet gives

$$
\left.\frac{\partial}{\partial z}
\mathcal J_1(\mathcal IP)(z,0)\right|_{z=0} =
b^{-1}(1-c).
$$

Their difference is

$$
\boxed{2b^{-1}c,}
$$

which does not tend to zero as $x_i\to\xi$.

The discrepancy is structural, not a small rational-approximation error.

The full identity explains it: conjugation does not merely exchange $Y^h$ and $Y^{-h}$. It also mixes logarithmic derivatives with transverse derivatives.

### The weighted-jet obstruction

Your original jet packet uses indices satisfying

$$
v_0s+\frac1\theta\sum_iw_i\beta_i<H.
$$

Under the shear in (1), a coefficient with index $(s,\boldsymbol0)$ generally receives contributions from indices such as

$$
(s-1,\mathbf e_i).
$$

For sufficiently separated weights $w_i/\theta>2v_0$, taking $s$ near $H/v_0$ makes the first index admissible while the second is not.

Consequently, the original weighted jet space is **not preserved by the Galois involution**.

This prevents us from simply permuting its rows and applying Lombardo's eigen-determinant argument. It also explains why symmetrizing the Laurent columns alone does not close the proof.
