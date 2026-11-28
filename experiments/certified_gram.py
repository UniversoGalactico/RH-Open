"""Rational enclosures for the authentic infinite Gram at FIXED dimension.

No floating-point arithmetic or external dependency. Not an asymptotic proof.
"""
from fractions import Fraction as Q
from math import lcm
from functools import lru_cache
import argparse
import json

from experiments.exact_checks import cell, prefix_gram, prefix_rhs, solve_positive


def weighted_period_tail(period, horizon):
    """Enclose sum_{j>horizon} period[j % len(period)] / (j*(j+1))."""
    if horizon < 0 or not period:
        raise ValueError('nonnegative horizon and nonempty period required')
    values = tuple(Q(v) for v in period)
    mean = sum(values, Q(0)) / len(values)
    s = lo = hi = Q(0)
    for k in range(1, len(values) + 1):
        s += values[(horizon+k) % len(values)] - mean
        lo, hi = min(lo, s), max(hi, s)
    w = Q(1, (horizon+1)*(horizon+2))
    base = mean / (horizon+1)
    return base + lo*w, base + hi*w


@lru_cache(maxsize=256)
def _residue_period(m, n):
    # n=1 encodes a single r_m, rather than a product.
    length = m if n == 1 else lcm(m,n)
    return tuple(Q(j % m,m) * (1 if n == 1 else Q(j % n,n))
                 for j in range(length))


def _scale_interval(interval, factor):
    a,b = (v*factor for v in interval)
    return min(a,b),max(a,b)


def _add_intervals(a,b):
    return a[0]+b[0],a[1]+b[1]


def _dot(a,b):
    return sum((x*y for x,y in zip(a,b)), Q(0))


def _matvec(A,x):
    return [_dot(row,x) for row in A]


def certify_energy(n: int, horizon: int, prefix: int | None = None):
    """Return exact [lower, upper] for ||a-c||_G^2, a uses prefix=N^2 by default.

    horizon is only an auxiliary evaluation horizon, never a replacement for prefix.
    Bounds enclose the infinite Gram; small fixed dimensions are the intended use.
    """
    if prefix is None:
        prefix=n*n
    if not 2<=n<=prefix<=horizon:
        raise ValueError('require 2 <= n <= prefix <= horizon')
    a=solve_positive(prefix_gram(n,prefix),prefix_rhs(n,prefix))
    F=prefix_gram(n,horizon)
    p=prefix_rhs(n,horizon)
    d=n-1
    Gtail=[[None]*d for _ in range(d)]
    for i in range(d):
        for k in range(i+1):
            Gtail[i][k]=Gtail[k][i]=weighted_period_tail(_residue_period(i+2,k+2),horizon)
    partial=[x-y for x,y in zip(p,_matvec(F,a))]
    t=[]
    for i in range(d):
        btail=weighted_period_tail(_residue_period(i+2,1),horizon)
        interval=_add_intervals((partial[i],partial[i]),btail)
        for k in range(d):
            interval=_add_intervals(interval,_scale_interval(Gtail[i][k],-a[k]))
        t.append(interval)
    z=[(lo+hi)/2 for lo,hi in t]
    e=[(hi-lo)/2 for lo,hi in t]
    x=solve_positive(F,z)
    # G >= F > 0; upper bound with F^{-1} and coordinate intervals for t.
    upper=_dot(z,x)+2*_dot(e,[abs(v) for v in x])
    for k in range(d):
        if e[k]:
            unit=[Q(int(i==k)) for i in range(d)]
            column=solve_positive(F,unit)
            upper+=e[k]*_dot(e,[abs(v) for v in column])
    # Lower bound by Cauchy-Schwarz in G: (x^T t)^2 / (x^T G x).
    if not any(x):
        return Q(0),upper
    numerator=max(Q(0),abs(_dot(x,z))-_dot([abs(v) for v in x],e))**2
    denominator=_dot(x,_matvec(F,x))
    for i in range(d):
        for k in range(d):
            denominator+=_scale_interval(Gtail[i][k],x[i]*x[k])[1]
    if denominator<=0:
        raise ArithmeticError('positive denominator required')
    lower=numerator/denominator
    if not 0<=lower<=upper:
        raise ArithmeticError('inconsistent certificate')
    return lower,upper


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int)
    parser.add_argument('--horizon',type=int)
    args=parser.parse_args()
    horizon=args.horizon if args.horizon is not None else 4*args.n*args.n
    if not 2<=args.n<=12 or not args.n**2<=horizon<=2000:
        parser.error('demo requires 2 <= n <= 12 and n^2 <= horizon <= 2000')
    lo,hi=certify_energy(args.n,horizon)
    # Decimal enclosure with outward rounding; full rationals are available via the API.
    scale=10**12
    l=lo.numerator*scale//lo.denominator
    u=-(-hi.numerator*scale//hi.denominator)
    def decimal(k):
        return f'{k//scale}.{k%scale:012d}'
    print(json.dumps({'scope':'FIXED_DIMENSION_INFINITE_GRAM_ENCLOSURE',
        'n':args.n,'prefix':args.n**2,'auxiliary_horizon':horizon,
        'squared_error_lower':decimal(l),'squared_error_upper':decimal(u),
        'rounding':'outward; 12 decimal places'},indent=2))


if __name__=='__main__':
    main()
