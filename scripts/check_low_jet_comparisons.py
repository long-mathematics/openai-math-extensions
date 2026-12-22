#!/usr/bin/env python3
"""Exact arithmetic checks for the one-block and independent-jet audit."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, isqrt


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def power(a, n):
    p = [1]
    for _ in range(n):
        p = mul(p, a)
    return p


def jets(f, t):
    return [sum(Q(c)*comb(k, j)*t**(k-j) for k, c in enumerate(f) if k >= j)
            for j in range(len(f))]


def determinant(rows):
    a = [list(map(Q, row)) for row in rows]
    ans = Q(1)
    for k in range(len(a)):
        i = next((i for i in range(k, len(a)) if a[i][k]), None)
        if i is None:
            return 0
        if k != i:
            a[k], a[i] = a[i], a[k]
            ans = -ans
        ans *= a[k][k]
        for i in range(k+1, len(a)):
            r = a[i][k]/a[k][k]
            for j in range(k, len(a)):
                a[i][j] -= r*a[k][j]
    return ans


def check_hermite():
    count = bounds = 0
    points = [Q(-2, 5), Q(0), Q(1, 3)]
    for rs in product(range(1, 4), repeat=3):
        for ts in (points, list(reversed(points)), [Q(1, 17), Q(1, 19), Q(1, 23)]):
            d = sum(rs)-1
            a = [[comb(k, j)*t**(k-j) if k >= j else 0 for k in range(d+1)]
                 for t, r in zip(ts, rs) for j in range(r)]
            expect = Q(1)
            for i in range(len(ts)):
                for h in range(i+1, len(ts)):
                    expect *= (ts[h]-ts[i])**(rs[i]*rs[h])
            assert determinant(a) == expect != 0
            l = (1+max(1, *map(abs, ts)))**d
            bound = abs(expect)/(factorial(d+1)*l**d)
            for f in ([1]+[0]*d, [(-1)**k*(k+1) for k in range(d+1)]):
                y = [sum(c*x for c, x in zip(row, f)) for row in a]
                assert max(map(abs, y)) >= bound
                bounds += 1
            count += 1
    print(f"Hermite: {count} exact signed determinants, {bounds} inverse-bound checks")


def check_near_far():
    count = 0
    for q in [3, 5, 11, 37, 100]:
        for sign in (1, -1):
            t = Q(sign, q)
            patterns = [
                [Q(0), t, t],
                [Q(0), Q(0), t, t/2, 3*t/2, Q(3)],
                [Q(0), -t, Q(5), Q(-4)],
                [t, t, t, t],
                [],
                [t+abs(t)/7, t-abs(t)/8, Q(0), Q(-3, 7)],
            ]
            for roots in patterns:
                f = [3]
                for z in roots:
                    f = mul(f, [-z.numerator, z.denominator])
                assert all(isinstance(c, int) for c in f)
                h = max(map(abs, f))
                d = len(f)-1
                D = max(1, d)
                near = [z for z in roots if abs(z-t) <= abs(t)/2]
                far = [z for z in roots if abs(z-t) > abs(t)/2]
                r = len(near)
                leading = f[-1]
                # Mahler product and the near-root count (no logarithms).
                M = Q(abs(leading))
                for z in roots:
                    M *= max(1, abs(z))
                assert M*M <= h*h*(D+1)
                assert M*(3*abs(t)/2)**r >= 1
                p = [1]
                for z in near:
                    p = mul(p, [t-z, Q(1)])
                g = [leading]
                for z in far:
                    g = mul(g, [t-z, Q(1)])
                f_jets = jets(f, t)
                assert mul(p, g) == f_jets
                # Invert Q by recurrence and compare to product estimate.
                inv = [Q(1)/g[0]]
                for j in range(1, r+1):
                    inv.append(-sum(g[i]*inv[j-i] for i in range(1, min(j, len(g)-1)+1))/g[0])
                m = len(far)
                for j, y in enumerate(inv):
                    n = comb(m+j-1, j) if m else int(j == 0)
                    assert abs(y) <= n*(2/abs(t))**j/abs(g[0])
                assert sum(f_jets[j]*inv[r-j] for j in range(r+1)) == 1
                assert max(map(abs, f_jets[:r+1])) >= abs(t)**D/((D+1)*4**D)
                count += 1
    print(f"one-block: {count} factored reciprocal and lower-jet checks")


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def sub(a,b,n):
    return tuple(x-n*y for x,y in zip(a,b))


def gauss(b,c):
    # Nearest projection reduction and swap until ordered.
    while True:
        if dot(c,c)<dot(b,b):
            b,c=c,b
        n = (Q(dot(b,c),dot(b,b))+Q(1,2))//1
        c=sub(c,b,n)
        if dot(c,c)>=dot(b,b):
            return b,c


def check_symmetric():
    maps = gram_checks = minima = 0
    for q, tau, xi in product([2,3,5], [3,4], [Q(-2,3),Q(1,5),Q(3,2)]):
        for D in range(1,6):
            for j in range(D+1):
                f = mul(power([q,0],D-j),power([q*xi,Q(q)**(1-tau)],j))
                expected = [Q(q)**(D-i*tau)*comb(j,i)*xi**(j-i) if i<=j else 0
                            for i in range(D+1)]
                assert f==expected
                maps+=1
    bases=[((Q(2),Q(0)),(Q(1),Q(3))),
           ((Q(1,3),Q(2)),(Q(3,2),Q(1,4))),
           ((Q(9),Q(1)),(Q(8),Q(1))),
           ((Q(1,4),Q(1,2)),(Q(1),Q(0)))]
    for u,v in bases:
        b,c=gauss(u,v)
        S,T=dot(b,b),dot(c,c)
        assert S<=T and 2*abs(dot(b,c))<=S
        assert abs(b[0]*c[1]-b[1]*c[0])==abs(u[0]*v[1]-u[1]*v[0])
        # Exhaust all points of norm <= |c| using exact inverse bounds.
        # If |z|^2<=T then abs(i),abs(j) <= sqrt(T)*inverse row norm.
        det=b[0]*c[1]-b[1]*c[0]
        limits=[isqrt((T*A/det**2).numerator//(T*A/det**2).denominator)+1 for A in (T,S)]
        best1=best2=T
        for i,j in product(range(-limits[0],limits[0]+1),range(-limits[1],limits[1]+1)):
            if i==j==0:
                continue
            z=tuple(i*x+j*y for x,y in zip(b,c))
            n=dot(z,z)
            best1=min(best1,n)
            if j: best2=min(best2,n)
        assert (best1,best2)==(S,T)
        minima+=1
        for D in range(1,5):
            basis=[mul(power(list(b),D-j),power(list(c),j)) for j in range(D+1)]
            for z in product([-1,0,1],repeat=D+1):
                if not any(z): continue
                f=[sum(a*x for a,x in zip(z,col)) for col in zip(*basis)]
                norm=sum(Q(x*x,comb(D,i)) for i,x in enumerate(f))
                weighted=sum(Q(a*a,comb(D,i))*S**(D-i)*T**i for i,a in enumerate(z))
                assert Q(1,2)**D*weighted<=norm<=Q(3,2)**D*weighted
                j=max(i for i,a in enumerate(z) if a)
                assert norm>=Q(1,4)**D*S**(D-j)*T**j
                gram_checks+=1
    print(f"symmetric: {maps} exact jet-product identities, {minima} exhaustive rank-two minima, {gram_checks} tensor Gram bounds")


def check_late_digit():
    count=0
    for prefix in ([3,7],[3,7,15,1],[2,1,2,1,1],[0,1,1,1,1,1,1,1]):
        p0,p1=0,1
        q0,q1=1,0
        for a in prefix:
            p0,p1=p1,a*p1+p0
            q0,q1=q1,a*q1+q0
        assert gcd(p1,q1)==1
        assert abs(p1*q0-p0*q1)==1
        A=2*q1*q1+1
        for r in [Q(1,2),Q(7,11),Q(1,1000)]:
            tail=A+r
            x=(p1*tail+p0)/(q1*tail+q0)
            assert abs(x-Q(p1,q1))==1/(q1*(q1*tail+q0))
            assert abs(x-Q(p1,q1))<Q(1,q1**4)
            count+=1
    print(f"continued fractions: {count} exact late-digit error identities")


if __name__=="__main__":
    check_hermite()
    check_near_far()
    check_symmetric()
    check_late_digit()
