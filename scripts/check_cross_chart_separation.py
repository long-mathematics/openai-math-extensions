#!/usr/bin/env python3
"""Fast exact checks of cross-chart and adjacent-Pade identities."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, lcm, prod


def mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for j, a in enumerate(f):
        for k, b in enumerate(g):
            out[j + k] += a * b
    return out


def ev(f, q, p):
    d = len(f) - 1
    return sum(c * q ** (d - k) * p**k for k, c in enumerate(f))


def det(mat):
    a = [list(map(Q, row)) for row in mat]
    ans = Q(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            ans = -ans
        ans *= a[k][k]
        for i in range(k + 1, len(a)):
            ratio = a[i][k] / a[k][k]
            for j in range(k + 1, len(a)):
                a[i][j] -= ratio * a[k][j]
            a[i][k] = 0
    assert ans.denominator == 1
    return ans.numerator


def resultant(f, g):
    d = len(f) - 1
    cols = []
    for poly in (f, g):
        for shift in range(d):
            cols.append([0] * shift + poly + [0] * (d - 1 - shift))
    return abs(det(list(zip(*cols))))


def check_charts():
    charts = [
        ([2, 1], [1, 3]),
        ([1, 0, 1], [0, 1, 0]),
        ([3, 0, 0, 1], [1, 0, 0, 2]),
        ([0, 2], [3, 0]),
        ([2, 1, 3], [1, 2, 1]),
    ]
    rs = [resultant(f, g) for f, g in charts]
    assert all(rs)
    chart_count = packet_count = 0
    for q in range(9):
        for p in range(-9, 10):
            if gcd(p, q) != 1:
                continue
            h = max(abs(p), q)
            vals = [(ev(f, q, p), ev(g, q, p)) for f, g in charts]
            contents = [gcd(*v) for v in vals]
            for (f, g), r, v, c in zip(charts, rs, vals, contents):
                assert c and r % c == 0
                d = len(f) - 1
                s = max(map(abs, f + g))
                j = 2 * d * factorial(2 * d - 1) * s ** (2 * d - 1)
                assert j * max(map(abs, v)) >= r * h**d
                assert max(map(abs, v)) <= (d + 1) * s * h**d
                chart_count += 1
            for inds in [(0, 1), (1, 2), (0, 2, 4), (3, 3, 4)]:
                coeffs = []
                entries = []
                for choice in product(range(2), repeat=len(inds)):
                    f = [1]
                    v = 1
                    for i, j in zip(inds, choice):
                        f = mul(f, charts[i][j])
                        v *= vals[i][j]
                    coeffs.append(f)
                    entries.append(v)
                    assert ev(f, q, p) == v
                assert gcd(*entries) == prod(contents[i] for i in inds)
                assert max(map(abs, entries)) == prod(max(map(abs, vals[i])) for i in inds)
                # Construct an integral normal from two entries and check
                # its restriction. Universal equations are possible.
                if q:
                    m = max(sum(abs(row[k]) for row in coeffs) for k in range(len(coeffs[0])))
                    for j in range(1, len(entries)):
                        a, b = entries[j], -entries[0]
                        c = gcd(a, b)
                        if not c:
                            continue
                        a, b = a // c, b // c
                        poly = [a * x + b * y for x, y in zip(coeffs[0], coeffs[j])]
                        assert ev(poly, q, p) == 0
                        if any(poly):
                            assert max(map(abs, poly)) >= h
                            assert m * max(abs(a), abs(b)) >= h
                packet_count += 1
    print(f"cross-charts: {chart_count} projective checks, {packet_count} tensor packets")


def log_bounds(a, n=100):
    x = Q(1, 2 * a + 1)
    lo = 2 * sum((x ** (2 * k + 1) / (2 * k + 1) for k in range(n)), Q())
    hi = lo + 2 * x ** (2 * n + 1) / ((2 * n + 1) * (1 - x * x))
    return lo, hi


def check_log_pade():
    packets = adjacency = 0
    for a in [1, 2, 3, 5, 10, 20, 100, 1000, 65536]:
        lo, hi = log_bounds(a)
        old = None
        d_n = 1
        # T > 4a+1, T < 4(a+1); use only rational bounds.
        r_lo = Q(4 * a + 1, 4)
        u_hi = 16 * (a + 1)
        for n in range(13):
            d_n = lcm(d_n, max(1, n))
            assert d_n <= 4**n
            # Differentiate expanded x^n (1-x)^n directly.
            f = [(-1)**k * comb(n, k) * comb(n + k, n) for k in range(n + 1)]
            an = ev(f, 1, -a)
            assert an == sum(comb(n, k)**2 * a**k * (a + 1)**(n-k) for k in range(n+1))
            # Synthetic division independent of the binomial-square formula.
            rem = f[:]
            rem[0] -= an
            quotient = [0] * n
            for k in range(n, 0, -1):
                quotient[k - 1] = rem[k]
                rem[k] -= quotient[k - 1]
                rem[k - 1] -= a * quotient[k - 1]
            assert not any(rem)
            beta = -sum((Q(c, k + 1) for k, c in enumerate(quotient)), Q())
            v = beta * d_n
            assert v.denominator == 1
            u = an * d_n
            assert 0 < u <= u_hi**n
            assert 0 < u * lo - v < u * hi - v <= r_lo**(-n)
            assert u * hi - v <= Q(1, a**(n+1))
            if old:
                old_u, old_v, old_d = old
                wedge = v * old_u - old_v * u
                assert wedge == Q(2 * old_d * d_n, n) > 0
                adjacency += 1
            old = (u, v, d_n)
            packets += 1
    print(f"logarithms: {packets} exact interval packets, {adjacency} exact adjacent determinants")


def check_jet_identity():
    count = 0
    # Exact Taylor identity including the full homogeneous denominator.
    for q in [2, 3, 7, 11]:
        for p in range(-3, 4):
            if gcd(q, p) != 1:
                continue
            for f in ([1, -3], [0, 2, -1], [1, 0, -4, 3], [2, -1, 3, 0, 1]):
                d = len(f) - 1
                xi = Q(7, 13)
                jets = [sum(c * comb(k, j) * xi**(k-j)
                            for k, c in enumerate(f) if k >= j)
                        for j in range(d+1)]
                assert q**d * sum(jet * (Q(p, q)-xi)**j for j, jet in enumerate(jets)) == ev(f, q, p)
                count += 1
    print(f"jets: {count} exact homogeneous Taylor identities")


if __name__ == "__main__":
    check_charts()
    check_log_pade()
    check_jet_identity()
