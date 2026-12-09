"""Exact finite checks for the conjugate jets and diagonal Padé approximants."""
from math import comb
from sympy import Matrix, Poly, Rational, sqrt, symbols

z, u, v = symbols("z u v")
b, inverse = 3 + 2*sqrt(2), 3 - 2*sqrt(2)


def jet(exponent, a, c, x, y, order):
    # Coefficients of exp(exponent*z) through the requested total degree.
    exponential = 1
    term = 1
    for k in range(1, order+1):
        term = term * exponent * z / k
        exponential += term
    polynomial = Poly(exponential * (x+z+u)**a * (y+z+v)**c, z, u, v)
    return sum(value*z**i*u**j*v**k for (i,j,k),value in polynomial.terms()
               if i+j+k <= order)


def check_shear():
    assert (b*inverse).expand() == 1
    sample = Rational(3, 4), Rational(8, 9)
    total = 0
    for order in (1, 3, 5):
        for exponent in (-2, -1, 0, 1, 2):
            for a, c in ((0, 0), (1, 0), (0, 2), (2, 1)):
                conjugate = jet(exponent, a, c, *sample, order)
                inverted = jet(-exponent, a, c, *sample, order)
                transformed = inverted.subs({z:-z,u:u+2*z,v:v+2*z}, simultaneous=True)
                # The common factor b**(-j*exponent) is a unit and cancels.
                assert Poly(conjugate-transformed,z,u,v).is_zero
                total += 1
    direct = jet(1, 1, 0, *sample, 1).coeff(z)
    wrong = jet(-1, 1, 0, *sample, 1).coeff(z)
    assert direct-wrong == 2*sample[0]
    return total


def pade(n):
    a = [Rational((-1)**k*comb(2*k,k),4**k*(2*k+1)) for k in range(2*n+1)]
    # Require the coefficients n+1 through 2n of q*G to vanish.
    matrix = Matrix([[a[k-j] for j in range(1,n+1)] for k in range(n+1,2*n+1)])
    tail = matrix.LUsolve(Matrix([-a[k] for k in range(n+1,2*n+1)]))
    q = [1, *tail]
    coefficients = [sum(q[j]*a[k-j] for j in range(min(k,n)+1)) for k in range(2*n+1)]
    assert all(x==0 for x in coefficients[n+1:])
    return sum(coefficients[:n+1])/sum(q)


if __name__ == "__main__":
    pairs = [(77,87),(1709149,1938945),(2432138120841,2759475797855)]
    for n,(p,q) in enumerate(pairs,1):
        assert pade(n) == Rational(p,q)
    print(f"{check_shear()} truncated jet comparisons and three exact Padé values passed.")
