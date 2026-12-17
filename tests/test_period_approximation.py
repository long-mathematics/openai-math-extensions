"""Finite arithmetic checks for the Paper IV companion."""

from itertools import combinations
from math import gcd, prod
import unittest


def prime_part(value, primes):
    """Return the positive part of a nonzero integer supported on primes."""
    if not value:
        raise ValueError("prime_part requires a nonzero integer")
    value = abs(value)
    part = 1
    for prime in primes:
        while value % prime == 0:
            value //= prime
            part *= prime
    return part


class PeriodApproximationTest(unittest.TestCase):
    def test_vanishing_order_sum(self):
        for d in range(1, 33):
            for n in range(d, 181):
                orders = sum(i // d for i in range(n + 1))
                dimensions = sum(n - j + 1 for j in range(d, n + 1, d))
                self.assertEqual(orders, dimensions)
                loss = n * (n + 1) // 2 - d * orders
                self.assertTrue(0 <= loss <= (d - 1) * (n + 1))

    def test_finite_prime_product(self):
        for p, q in [(2, 9), (45, 5), (7, 6), (-24, 60)]:
            for primes in [(), (2,), (2, 3, 5)]:
                for n in range(1, 16):
                    coordinates = (p**i * q**(n-i) for i in range(n + 1))
                    self.assertEqual(
                        prod(prime_part(v, primes) for v in coordinates),
                        prime_part(p * q, primes)**(n * (n + 1) // 2),
                    )

    def test_gamma_stabilizers(self):
        for m in range(2, 13):
            for size in range(m + 1):
                for support in combinations(range(m), size):
                    fixed = sum(all(k*j % m == 0 for j in support) for k in range(m))
                    self.assertEqual(fixed, gcd(m, *support))
        self.assertEqual(2 * (12 // gcd(12, 4, 3)), 24)
