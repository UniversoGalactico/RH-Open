"""Finite, exact checks derived from the archive; not a proof of RH."""
from fractions import Fraction as Q
from math import gcd, isqrt
from itertools import product
import json


def mobius(n: int) -> int:
    if n < 1:
        raise ValueError('positive integer required')
    result, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            result = -result
            if n % p == 0:
                return 0
        p += 1
    return -result if n > 1 else result


def divisors(n: int) -> list[int]:
    if n < 1:
        raise ValueError('positive integer required')
    low = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return sorted(set(low + [n//d for d in low]))


def jordan2(n: int) -> int:
    return sum(mobius(d) * (n//d)**2 for d in divisors(n))


def cell(n: int, j: int) -> Q:
    if n < 2 or j < 1:
        raise ValueError('n >= 2 and j >= 1 required')
    return Q(j % n, n)


def prefix_gram(n: int, jmax: int) -> list[list[Q]]:
    if n < 2 or jmax < 1:
        raise ValueError('n >= 2, jmax >= 1 required')
    v = [[cell(i,j) for i in range(2,n+1)] for j in range(1,jmax+1)]
    return [[sum((v[j-1][a]*v[j-1][b]/(j*(j+1)) for j in range(1,jmax+1)),Q(0))
             for b in range(n-1)] for a in range(n-1)]


def affine_gram(cells: list[tuple[int,int]]) -> list[list[Q]]:
    if any(a < 1 or not 1 <= b <= a for a,b in cells):
        raise ValueError('invalid interval label')
    return [[gcd(a,c)*max(Q(0), min(Q(b,a),Q(d,c))-max(Q(b-1,a),Q(d-1,c)))
             for c,d in cells] for a,b in cells]


def ldlt_pivots(matrix: list[list[Q]]) -> list[Q]:
    """Exact positive-definiteness check, not a floating-point eigenvalue test."""
    n=len(matrix)
    if any(len(row)!=n for row in matrix) or any(matrix[i][j]!=matrix[j][i] for i in range(n) for j in range(i)):
        raise ValueError('square symmetric matrix required')
    l=[[Q(int(i==j)) for j in range(n)] for i in range(n)]
    d=[]
    for i in range(n):
        p=Q(matrix[i][i])-sum(l[i][k]**2*d[k] for k in range(i))
        if p<=0:
            raise ValueError('matrix not positive definite')
        d.append(p)
        for j in range(i+1,n):
            l[j][i]=(Q(matrix[j][i])-sum(l[j][k]*l[i][k]*d[k] for k in range(i)))/p
    return d


def variance_direct(c: dict[int,Q]) -> Q:
    return sum((x*y*Q(gcd(m,n)**2-1,12*m*n) for m,x in c.items() for n,y in c.items()),Q(0))


def divisor_transform(c: dict[int,Q], n: int) -> dict[int,Q]:
    return {d:sum((Q(c.get(d*k,0),k) for k in range(1,n//d+1)),Q(0)) for d in range(2,n+1)}


def inverse_transform(t: dict[int,Q], n: int) -> dict[int,Q]:
    return {d:sum((Q(mobius(k),k)*t[d*k] for k in range(1,n//d+1)),Q(0)) for d in range(2,n+1)}


def variance_divisor(c: dict[int,Q], n: int) -> Q:
    t=divisor_transform(c,n)
    return sum((Q(jordan2(d),12*d*d)*x*x for d,x in t.items()),Q(0))


def m_sum(x: int) -> Q:
    return sum((Q(mobius(n),n) for n in range(1,x+1)),Q(0))


def balazard_scaled_coordinate(M: int, d: int) -> Q:
    """Coordinate divided by sqrt(d(d+1)); no irrational arithmetic required."""
    if M < 1 or d < 1:
        raise ValueError('positive integers required')
    return m_sum(M//(d+1))/(d+1)-m_sum(M//d)/d


def balazard_direct(M: int, d: int) -> Q:
    """Independent finite expansion of S_M, with same normalization."""
    s=Q(0)
    for k in range(1,M+1):
        for e in divisors(k):
            if e==d+1:
                s+=Q(mobius(k//e),k)
            elif e==d:
                s-=Q(mobius(k//e),k)
    return s



def normalized_balazard_kernel(a: int, b: int) -> Q:
    """C(a,b) divided by zeta(2)/zeta(4), hence rational."""
    if a < 1 or b < 1:
        raise ValueError('positive integer labels required')
    r=a*b//gcd(a,b)**2
    sign=mobius(r)
    if not sign:
        return Q(0)
    value=Q(sign,r)
    for p in divisors(r):
        if mobius(p)==-1 and len(divisors(p))==2:
            value*=Q(p*p,p*p+1)
    return value


def check_all() -> dict[str,int]:
    counts={}
    for n in range(1,101):
        if sum(jordan2(d) for d in divisors(n))!=n*n:
            raise AssertionError('Jordan divisor identity')
    counts['jordan_identity']=100
    for n in range(2,9):
        p=prefix_gram(n,n*n)
        q=prefix_gram(n,n*n+5)
        ldlt_pivots(p)
        for i,j in product(range(n-1),repeat=2):
            if not Q(0)<=q[i][j]-p[i][j]<=Q(1,n*n+1):
                raise AssertionError('entrywise tail bound')
    counts['prefix_dimensions']=7
    for A in range(1,7):
        cells=[(a,b) for a in range(1,A+1) for b in range(1,a+1)]
        p=ldlt_pivots(affine_gram(cells))
        if not all(0<x<=1 for x in p):
            raise AssertionError('affine Gram pivots')
    counts['affine_scales']=6
    for n in range(2,8):
        for vals in product((-1,0,1),repeat=n-1):
            c={d:Q(x) for d,x in enumerate(vals,2)}
            if inverse_transform(divisor_transform(c,n),n)!=c:
                raise AssertionError('inverse transform')
            if variance_direct(c)!=variance_divisor(c,n):
                raise AssertionError('variance identity')
            counts['variance_and_inverse_vectors']=counts.get('variance_and_inverse_vectors',0)+1
    for M in range(1,21):
        for d in range(1,M+3):
            if balazard_scaled_coordinate(M,d)!=balazard_direct(M,d):
                raise AssertionError('Balazard coordinates')
            counts['balazard_coordinates']=counts.get('balazard_coordinates',0)+1
    return counts




def prefix_rhs(n: int, jmax: int) -> list[Q]:
    """Finite inner products against the constant function 1."""
    if n < 2 or jmax < 1:
        raise ValueError('n >= 2 and jmax >= 1 required')
    return [sum((cell(i,j)/ (j*(j+1)) for j in range(1,jmax+1)),Q(0))
            for i in range(2,n+1)]


def solve_positive(matrix: list[list[Q]], rhs: list[Q]) -> list[Q]:
    """Solve a finite SPD system exactly using rational elimination."""
    if len(rhs)!=len(matrix):
        raise ValueError('dimension mismatch')
    ldlt_pivots(matrix)
    n=len(rhs)
    a=[[Q(x) for x in row]+[Q(y)] for row,y in zip(matrix,rhs)]
    for k in range(n):
        p=a[k][k]
        a[k]=[x/p for x in a[k]]
        for i in range(k+1,n):
            q=a[i][k]
            if q:
                a[i]=[x-q*y for x,y in zip(a[i],a[k])]
    ans=[Q(0)]*n
    for i in range(n-1,-1,-1):
        ans[i]=a[i][-1]-sum(a[i][j]*ans[j] for j in range(i+1,n))
    return ans


def finite_tail_check(n: int, j: int, horizon: int) -> Q:
    """Finite analogue of the signed-tail identity; horizon is NOT infinity."""
    if not n>=2 or not n<=j<horizon:
        raise ValueError('require 2 <= n <= j < horizon')
    F=prefix_gram(n,j)
    G=prefix_gram(n,horizon)
    a=solve_positive(F,prefix_rhs(n,j))
    c=solve_positive(G,prefix_rhs(n,horizon))
    t=[sum((cell(i,k)*(1-sum(x*cell(m,k) for m,x in enumerate(a,2)))/(k*(k+1))
              for k in range(j+1,horizon+1)),Q(0)) for i in range(2,n+1)]
    d=[y-x for x,y in zip(a,c)]
    if [sum(row[k]*d[k] for k in range(len(d))) for row in G]!=t:
        raise AssertionError('finite signed-tail identity')
    energy=sum(d[i]*G[i][k]*d[k] for i in range(len(d)) for k in range(len(d)))
    if energy!=sum(x*y for x,y in zip(t,solve_positive(G,t))) or energy<0:
        raise AssertionError('finite signed-tail energy')
    return energy


def affine_pivot(A: int, B: int, *, earlier_scales_only: bool=False) -> Q:
    """Exact residual for the finite affine Gram, not the authentic infinite Gram."""
    if not 1 <= B <= A:
        raise ValueError('require 1 <= B <= A')
    labels=[(a,b) for a in range(1,A) for b in range(1,a+1)]
    if not earlier_scales_only:
        labels.extend((A,b) for b in range(1,B))
    labels.append((A,B))
    return ldlt_pivots(affine_gram(labels))[-1]


if __name__=='__main__':
    print(json.dumps({'scope':'FINITE_EXACT_ONLY','checks':check_all()},indent=2))
