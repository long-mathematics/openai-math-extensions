# Quadratic logarithms and interpolation jets

The October discussion used $\xi=\log(1+\sqrt{2})$ to test the limits of scalar exponential certificates. The [original shear calculation](galois-shear.md) gives an exact identity for interpolation jets conjugated in $\mathbb Q(\sqrt{2})$ and exhibits a weighted jet space that fails to be invariant. The determinant estimate needed to deduce $\mu(\xi)=2$ remains open.

### Rational pullbacks

**Polynomial and rational pullback theorem.** Suppose $x$ is real, $R\in\mathbb Q(X)$ is a nonconstant rational function defined at $x$, and $\xi=R(x)$ is transcendental. Put

$$
D=\max(\deg P,\deg Q),
\qquad R=P/Q
$$

with $P,Q\in\mathbb Z[X]$ coprime. Then

$$
\boxed{\mu(x)\le D\,\mu(\xi).}
$$

To see this, a rational approximation $p/q$ to $x$ produces

$$
R(p/q)=\frac{A}{B},\qquad B\ll q^D.
$$

The derivative satisfies $R'(x)\ne0$ because otherwise $x$ would be algebraic. Thus, locally,

$$
|R(x)-R(p/q)|\asymp |x-p/q|.
$$

The definition of $\mu(\xi)$ therefore gives the claimed inequality.

### Rational differential equation and Padé test

The analytic branch $F(z)=\mathrm{arsinh}(z)$ satisfies $(1+z^2)F''+zF'=0$, $F(0)=0$, and $F'(0)=1$. Write $G(w)=F(\sqrt w)/\sqrt w$. Then $G(1)=\xi$, and its coefficient of $w^k$ is $(-1)^k\binom{2k}{k}/(4^k(2k+1))$. The first three diagonal Padé approximants at one equal $77/87$, $1709149/1938945$ and $2432138120841/2759475797855$. Three finite evaluations give no asymptotic denominator bound.

The proposed holonomy method would require integral $A_n,B_n$ with $|A_n\xi-B_n|\le e^{-an+o(n)}$, $|A_n|\le e^{bn+o(n)}$, $a,b>0$, and consecutive determinant $A_n B_{n+1}-A_{n+1} B_n\ne 0$ eventually. For denominator $q$, choose $n$ just beyond $(\log q)/(a-\varepsilon)$ so that both errors are below $1/(2q)$. For at least one of the two indices $t=n,n+1$, $|A_t p-B_t q|\ge1$. Hence $|\xi-p/q|\ge1/(2q|A_t|)$, giving $\mu(\xi)\le1+b/a$ as $\varepsilon\downarrow0$. Existence of a balanced construction with $a=b$ is an open condition in this argument.

Run `python3 verify.py` with SymPy to check finite jets by direct expansion and reconstruct the Padé table over the rationals.
