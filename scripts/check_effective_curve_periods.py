#!/usr/bin/env python3
"""Finite exact-arithmetic checks, not an effective all-height theorem.
Run with Python 3.11+ and assertions enabled. No third-party dependencies.
"""
from fractions import Fraction as F
from math import comb, gcd
from itertools import product


def atan_bounds(x, n=128):
    # Alternating series, 0<x<1; n even gives a lower sum.
    assert 0 < x < 1 and n % 2 == 0
    s = sum(((-1)**j * x**(2*j+1) / (2*j+1)
             for j in range(n)), F(0))
    return s, s+x**(2*n+1)/(2*n+1)


def pi_bounds():
    a,b = atan_bounds(F(1,5))
    c,d = atan_bounds(F(1,239))
    return 16*a-4*d,16*b-4*c


def log2_bounds(n=128):
    x=F(1,3)
    s=2*sum((x**(2*j+1)/(2*j+1) for j in range(n)),F(0))
    return s,s+2*x**(2*n+1)/((2*n+1)*(1-x*x))


def euler_bounds(offset, step, power, factor, n=128):
    # d_k = integral x^(offset-1) (1-x^step)^k (-log x)^(power-1)/(power-1)!
    # 0 <= d_k <= offset^(-power); geometric positive tail.
    values=[F(1,(offset+step*j)**power) for j in range(n)]
    s=F(0)
    for k in range(n):
        d=values[0]
        assert 0 <= d <= F(1,offset**power)
        s += d / 2**(k+1)
        values=[a-b for a,b in zip(values,values[1:])]
    return factor*s, factor*(s+F(1,offset**power * 2**n))


def elliptic_bounds(n=128):
    # Complete elliptic integral with parameter m=1/2 (not modulus 1/2).
    a,b=pi_bounds()
    s=sum((F(comb(2*j,j)**2,2**(5*j)) for j in range(n)),F(0))
    # binom(2j,j) <= 4^j, tail <= sum_{j>=n} 2^(-j).
    return a*s/2, b*(s+F(2,2**n))/2


def common_convergents(lo, hi, limit):
    # Same floors on transformed interval prove identical continued-fraction digits.
    p0,p1,q0,q1=0,1,1,0
    out=[]
    while True:
        d=lo.numerator//lo.denominator
        assert d == hi.numerator//hi.denominator, 'need a narrower interval'
        p,q=d*p1+p0,d*q1+q0
        if q>limit:
            return out
        assert q>0
        out.append((p,q))
        assert lo>d and hi>d
        lo,hi=1/(hi-d),1/(lo-d)
        p0,p1,q0,q1=p1,p,q1,q


def distance(lo,hi,p,q):
    z=F(p,q)
    if z < lo:
        return lo-z
    if z > hi:
        return z-hi
    return F(0)


def legendre_certificate(lo,hi,limit):
    candidates=common_convergents(lo,hi,limit)
    assert candidates
    best=min((q*q*distance(lo,hi,p,q),p,q) for p,q in candidates)
    assert 0 < best[0]
    # All other REDUCED fractions have q^2*error >= 1/2 by Legendre.
    bound=min(F(1,2),best[0])
    # Writing a fraction unreduced only increases q^2 times the error.
    return bound,best[1],best[2],len(candidates)


def direct_check(lo,hi,limit):
    # Independent finite verification using nearby rationals, no continued fractions.
    # For each q the two integers bracketing q*lo suffice if both floors agree.
    ans=F(1,2)
    for q in range(1,limit+1):
        a=q*lo; b=q*hi
        p=a.numerator//a.denominator
        assert p==b.numerator//b.denominator
        for r in (p,p+1):
            ans=min(ans,q*q*distance(lo,hi,r,q))
    return ans


def midpoint_audit(lo,hi,limit,reported):
    # Independent search: apply Legendre to the rational midpoint, not xi.
    # If xi violated the reported c, then q^2 |mid - p/q| < c+Q^2*radius < 1/2.
    mid=(lo+hi)/2
    radius=(hi-lo)/2
    assert reported+limit*limit*radius < F(1,2)
    assert mid.denominator>limit
    a,b=mid.numerator,mid.denominator
    p0,p1,q0,q1=0,1,1,0
    while b:
        digit,remainder=divmod(a,b)
        p,q=digit*p1+p0,digit*q1+q0
        if q>limit: break
        assert q*q*(abs(mid-F(p,q))-radius) >= reported
        a,b=b,remainder
        p0,p1,q0,q1=p1,p,q1,q


def independent_euler_check(offset,step,power,factor,n=128):
    # Direct binomial sums instead of successive finite differences.
    s=sum((sum((F((-1)**j*comb(k,j),(offset+step*j)**power)
               for j in range(k+1)),F(0))/2**(k+1)
           for k in range(n)),F(0))
    assert euler_bounds(offset,step,power,factor,n)[0]==factor*s


def filtration_check():
    # Independent counting vs closed forms; exact coefficient-height/root tests.
    n_cases=0
    for d in range(1,13):
        for k in range(2,19):
            N=k*d-1
            A=sum(i//d for i in range(N+1))
            R=sum(i%d for i in range(N+1))
            B=N*(N+1)//2
            assert A == d*k*(k-1)//2 and R==k*d*(d-1)//2
            assert B==d*A+R
            assert F(2*R,A)==F(2*(d-1),k-1)
            n_cases+=1
    # Tensor coordinates and exact determinant of two near vectors (sign convention).
    # Rational root divisibility including zero leading/trailing coefficients.
    for q in range(2,30):
        for p in range(-30,31):
            if gcd(p,q)!=1: continue
            # (q*T-p)*(1-2*T^2), padded with a zero leading coefficient.
            coeff=[-p,q,2*p,-2*q,0]
            N=len(coeff)-1
            v=[q**(N-j)*p**j for j in range(N+1)]
            assert sum(a*b for a,b in zip(coeff,v))==0
            lead=next(c for c in reversed(coeff) if c)
            assert lead%q==0 and max(map(abs,coeff))>=max(abs(p),q)
            assert max(map(abs,coeff)) == 2*max(abs(p),q)
    # Exhaust all smaller coefficient boxes for low-degree Veronese vectors.
    for p,q in product(range(-4,5),range(1,5)):
        if gcd(p,q)!=1: continue
        h=max(abs(p),q)
        for N in range(1,4):
            v=[q**(N-j)*p**j for j in range(N+1)]
            assert max(map(abs,v))==h**N
            assert sum(a*b for a,b in zip([-p,q]+[0]*(N-1),v))==0
            for cs in product(range(1-h,h),repeat=N+1):
                if any(cs): assert sum(a*b for a,b in zip(cs,v))!=0
    return n_cases


def main():
    print('filtration identities:',filtration_check(),'cases')
    bounds={'pi':pi_bounds(),'log(2)':log2_bounds(),
            'zeta(3)':euler_bounds(1,1,3,F(4,3)),
            'Catalan G':euler_bounds(1,2,2,F(1)),
            'K(m=1/2)':elliptic_bounds()}
    independent_euler_check(1,1,3,F(4,3))
    independent_euler_check(1,2,2,F(1))
    Q=10**12
    for name,(lo,hi) in bounds.items():
        assert 0 < hi-lo < F(1,2**120)
        short=legendre_certificate(lo,hi,500)[0]
        assert short==direct_check(lo,hi,500), name
        c,p,q,n=legendre_certificate(lo,hi,Q)
        # Report a rigorous downward rounding, not a floating-point comparison.
        scale=10**9
        a=(c*scale).numerator//(c*scale).denominator
        assert a>0
        midpoint_audit(lo,hi,Q,F(a,scale))
        print(f'{name}: q<=10^12, q^2*error >= {a}/{scale}; '
              f'lowest convergent lower bound at {p}/{q}; {n} convergents')
    print('All finite checks passed (no claim beyond the tested range).')

if __name__=='__main__':
    main()
