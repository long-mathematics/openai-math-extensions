#!/usr/bin/env python3
"""Exact checks of three example families in Sections 7 and 9 of Paper IV."""

from functools import cache
from math import gcd, isqrt, lcm

from sympy import Poly, resultant, symbols


@cache
def units(modulus):
    return tuple(k for k in range(1, modulus) if gcd(k, modulus) == 1)


def check_cyclotomic():
    """Compare the signed stabilizer in (7.4) with the real cyclotomic degree."""
    count = 0
    for m in range(1, 101):
        # a = i, b = exp(2 pi i / (4m)). The action on i fixes the sign.
        q = 4 * m
        orders = []
        for k in units(q):
            sign = 1 if k % 4 == 1 else -1
            orders.append(q // gcd(q, k - sign))
        if lcm(*orders) != m:
            raise AssertionError(f"Wrong least power for m={m}")

        for n in range(1, 3 * m + 1):
            # Q(i, b^n) is cyclotomic of order lcm(4, ord(b^n)).
            conductor = lcm(4, q // gcd(q, n))
            degree = len(units(conductor)) // 2
            fixed = sum(n % order == 0 for order in orders)
            if degree * fixed != len(orders) or (degree == 1) != (n % m == 0):
                raise AssertionError(f"Wrong invariant degree for m={m}, N={n}")
            count += 1
    return count


def check_quadratic():
    """Test the sign change directly in the invariant generators of K_N."""
    count = 0
    for j in range(1, 45):
        for sign in (-1, 1):
            # a = sqrt(D), b = j + a has norm sign. Exclude D = 0.
            d = j * j - sign
            if d == 0:
                continue
            if isqrt(d) ** 2 == d:
                raise AssertionError(f"Expected a quadratic extension for D={d}")

            # Track b^n = p + q*a and b^(-n) = r + s*a independently.
            p, q = 1, 0
            r, s = 1, 0
            for n in range(1, 41):
                p, q = j * p + d * q, p + j * q
                r, s = sign * (j * r - d * s), sign * (j * s - r)
                # b^n + b^(-n) and a*(b^n - b^(-n)) must both be rational.
                rational = q + s == 0 and p == r
                if rational != (sign == 1 or n % 2 == 0):
                    raise AssertionError(f"Wrong sign test for j={j}, D={d}, N={n}")
                count += 1
    return count


def check_logarithms():
    """Check the degrees of (1 + 2^(1/n))^N in Corollary 9.4."""
    x, y = symbols("x y")
    count = 0
    for n in range(1, 13):
        for power in range(1, 13):
            f = Poly(resultant(x**n - 2, y - (1 + x)**power, x), y)
            if f.degree() != n or not f.is_irreducible:
                raise AssertionError(f"Wrong power degree for n={n}, N={power}")
            count += 1
    return count


if __name__ == "__main__":
    print(f"Paper IV cyclotomic degrees checked: {check_cyclotomic()}")
    print(f"Paper IV quadratic sign cases checked: {check_quadratic()}")
    print(f"Paper IV logarithm argument degrees checked: {check_logarithms()}")
