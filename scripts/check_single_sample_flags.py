#!/usr/bin/env python3
"""Exact checks of the one-sample divided-power and Plucker identities.
No approximation theorem is asserted. Python 3.11+, no dependencies.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, prod


def mul(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),F(0))
             for j in range(len(B[0]))] for i in range(len(A))]


def gamma(M,m):
    a,b=M[0]; c,d=M[1]
    # Divided tensor basis: sum of words of each weight, no factorial divisions.
    return [[sum((comb(m-i,j-k)*comb(i,k)*a**(m-i-j+k)*b**(j-k)*c**(i-k)*d**k
                  for k in range(max(0,j-(m-i)),min(i,j)+1)),F(0))
             for j in range(m+1)] for i in range(m+1)]


def gamma_words(M,m):
    # Independent definition by expanding individual words and selecting a fixed
    # output word of each weight; avoids binomial formulas entirely.
    G=[[F(0) for _ in range(m+1)] for _ in range(m+1)]
    for word in product((0,1),repeat=m):
        j=sum(word)
        for i in range(m+1):
            target=(0,)*(m-i)+(1,)*i
            G[i][j]+=prod(M[o][w] for o,w in zip(target,word))
    return G


def det(A):
    A=[list(map(F,row)) for row in A]; ans=F(1)
    for i in range(len(A)):
        k=next((k for k in range(i,len(A)) if A[k][i]),None)
        if k is None: return F(0)
        if k!=i:
            A[i],A[k]=A[k],A[i];ans=-ans
        x=A[i][i];ans*=x
        for k in range(i+1,len(A)):
            a=A[k][i]/x
            for j in range(i+1,len(A)): A[k][j]-=a*A[i][j]
            A[k][i]=0
    return ans


def minor(A,I,r):
    return det([[A[i][j] for j in range(r)] for i in I])


def weight(I):
    r=len(I); D=sum(I)-r*(r-1)//2
    V=F(prod(b-a for a,b in combinations(I,2)),prod(factorial(j) for j in range(r)))
    assert D>=0 and V.denominator==1 and V>=1
    return D,int(V)


def complete(p,q):
    assert q>=1 and gcd(p,q)==1
    b=(-pow(p,-1,q))%q if q>1 else 0
    if 2*b>q: b-=q
    s=(1+p*b)//q
    assert q*s-p*b==1 and 2*abs(b)<=q
    return [[q,b],[p,s]]


def compound(G,r):
    Is=list(combinations(range(len(G)),r))
    return [[det([[G[i][j] for j in J] for i in I]) for J in Is] for I in Is]


def verify_compression(m,r):
    K=r*(m-r+1)
    Is=list(combinations(range(m+1),r))
    T=[[V if D==j else 0 for j in range(K+1)] for D,V in map(weight,Is)]
    for j in range(K+1):
        g=gcd(*(row[j] for row in T))
        assert g>=1 and comb(K,j)%g==0
    # Independently verify the SL2 intertwiner on basis vectors, for upper,
    # lower and mixed integral unimodular matrices.
    for g in ([[1,2],[0,1]],[[1,0],[-1,1]],[[2,1],[1,1]]):
        assert mul(compound(gamma(g,m),r),T)==mul(T,gamma(g,K))


def main():
    samples=[(0,1),(1,2),(-2,3),(7,4),(-7,5),(13,8)]
    count=0; reps=0
    for p,q in samples:
        X=complete(p,q)
        xi=F(p,q)+F((-1)**p if p>=0 else (-1)**(-p),2*q**3)
        A=[[1,0],[-xi,1]]; S=[[F(1,q),0],[0,q]]
        t=F(X[0][1],q); eta=q*(p-q*xi)
        B=mul(S,mul(A,X))
        assert B==mul([[1,0],[eta,1]],[[1,t],[0,1]])
        for m in range(1,7):
            GX=gamma(X,m); GAX=gamma(mul(A,X),m); GB=gamma(B,m)
            assert GX==gamma_words(X,m) and GB==gamma_words(B,m)
            assert det(GX)==1 and all(x.denominator==1 for row in GX for x in row)
            assert GB==mul(gamma(S,m),GAX) and GAX==mul(gamma(A,m),GX)
            for r in range(1,m+1):
                K=r*(m-r+1); height=max(abs(p),q); coords=[]; seen=set(); masses={}
                for I in combinations(range(m+1),r):
                    D,V=weight(I);assert D<=K;seen.add(D);masses[D]=masses.get(D,0)+V
                    exact=V*q**(K-D)*p**D
                    assert minor(GX,I,r)==exact
                    assert minor(GAX,I,r)==V*q**(K-D)*(p-q*xi)**D
                    assert minor(GB,I,r)==V*eta**D
                    coords.append(exact);count+=1
                assert seen==set(range(K+1)) and gcd(*coords)==1
                assert height**K<=max(map(abs,coords))<=max(masses.values())*height**K
                I0=tuple(range(r)); I1=tuple(range(r-1))+(r,)
                assert weight(I0)==(0,1) and weight(I1)==(1,r)
                assert -r*p*minor(GX,I0,r)+q*minor(GX,I1,r)==0
                reps+=1
    for m in range(1,5):
        for r in range(1,m+1): verify_compression(m,r)
    print(f'Passed {count} exact flag-minor identities over {reps} packets; independent tensor-word expansion, determinant and 30 intertwiner checks.')
    print('Checks are algebraic identities, not an effective irrationality-measure proof.')

if __name__=='__main__':
    main()
