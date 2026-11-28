"""Controls for rational enclosures; not a formal verification of the proof."""
import unittest
from fractions import Fraction as Q
from itertools import product
from math import lcm
from experiments.certified_gram import weighted_period_tail, certify_energy
from experiments.exact_checks import cell, prefix_gram, prefix_rhs, solve_positive, normalized_balazard_kernel, ldlt_pivots, mobius, gcd


def direct_residual(n, c, horizon):
    return sum((1-sum(c[k-2]*cell(k,j) for k in range(2,n+1)))**2
               / (j*(j+1)) for j in range(1,horizon+1))


def independent_error_interval(n, prefix, K):
    """Use projection minima and crude positive-tail bounds, not matrix inversion order."""
    a=solve_positive(prefix_gram(n,prefix),prefix_rhs(n,prefix))
    cK=solve_positive(prefix_gram(n,K),prefix_rhs(n,K))
    aK=direct_residual(n,a,K)
    cKerr=direct_residual(n,cK,K)
    period=lcm(*range(2,n+1))
    # For each residue in one period, bound its exact tail mass by monotone
    # integral comparison: 1/[L(j+1)] <= sum w(j+kL) <= w(j)+1/[Lj].
    def tail_bounds(c):
        lo=hi=Q(0)
        for j in range(K+1,K+period+1):
            value=(1-sum(c[k-2]*Q(j%k,k) for k in range(2,n+1)))**2
            lo+=value*Q(1,period*(j+1))
            hi+=value*(Q(1,j*(j+1))+Q(1,period*j))
        return lo,hi
    alo,ahi=tail_bounds(a)
    _,chi=tail_bounds(cK)
    # Full error at c* is >= finite optimum and <= full error at cK.
    return max(Q(0),aK-cKerr+alo-chi),aK-cKerr+ahi


class CertifiedGramTests(unittest.TestCase):
    def test_constant_period_exact(self):
        for H in (0,1,100):
            self.assertEqual(weighted_period_tail([Q(-3,7)]*4,H),(Q(-3,7*(H+1)),)*2)

    def test_period_tail_against_independent_integral_bounds(self):
        for L in (1,2,3,4):
            for values in product((-1,0,2),repeat=L):
                for H in (0,1,L+2,11):
                    lo,hi=weighted_period_tail(values,H)
                    K=H+80
                    direct=sum((Q(values[j%L],j*(j+1)) for j in range(H+1,K+1)),Q(0))
                    # Independent sign-aware integral enclosure of remaining residue masses.
                    low=high=direct
                    for j in range(K+1,K+L+1):
                        v=values[j%L]
                        ab=(v*Q(1,L*(j+1)),v*(Q(1,j*(j+1))+Q(1,L*j)))
                        low+=min(ab);high+=max(ab)
                    self.assertLessEqual(lo,high)
                    self.assertLessEqual(low,hi)

    def test_single_coordinate_zero_error(self):
        # Every odd cell has r_2=1/2, every even cell r_2=0.
        # The exact finite and infinite minimizers both equal 2.
        for H in (4,7,32):
            lo,hi=certify_energy(2,H)
            self.assertEqual(lo,0)
            self.assertGreaterEqual(hi,0)

    def test_fixed_dimension_enclosures_overlap_independent_bounds(self):
        for n in (3,4,5):
            lo,hi=certify_energy(n,4*n*n)
            altlo,althi=independent_error_interval(n,n*n,160)
            self.assertLessEqual(lo,althi)
            self.assertLessEqual(altlo,hi)
            self.assertGreater(hi,0)

    def test_enclosure_shrinks_on_selected_examples(self):
        for n in (3,4,5,6):
            a,b=certify_energy(n,4*n*n)
            c,d=certify_energy(n,16*n*n)
            self.assertLess(d-c,b-a)
            self.assertLessEqual(a,d)
            self.assertLessEqual(c,b)

    def test_balazard_normalized_kernel(self):
        K=normalized_balazard_kernel
        self.assertEqual(K(1,1),1)
        self.assertEqual(K(1,2),Q(-2,5))
        self.assertEqual(K(1,4),0)
        self.assertEqual(K(1,6),Q(3,25))
        for a,b in product(range(1,9),repeat=2):
            self.assertEqual(K(a,b),K(b,a))
            self.assertEqual(K(a,b),K(3*a,3*b))
        for n in (2,5,10,16):
            self.assertTrue(all(v>0 for v in ldlt_pivots([[K(a,b) for b in range(1,n+1)] for a in range(1,n+1)])))

    def test_local_prime_tensor(self):
        K=normalized_balazard_kernel
        labels=list(product(range(3),range(3),range(2)))
        def local(p,i,j):
            return Q(1) if i==j else -Q(p,p*p+1) if abs(i-j)==1 else Q(0)
        for e,f in product(labels,repeat=2):
            a=2**e[0]*3**e[1]*5**e[2]
            b=2**f[0]*3**f[1]*5**f[2]
            self.assertEqual(K(a,b),local(2,e[0],f[0])*local(3,e[1],f[1])*local(5,e[2],f[2]))

    def test_balazard_kernel_series_bounds(self):
        # Independent truncation of the original coordinate inner product.
        # For reduced a,b, the missing terms have absolute sum <= 1/(a*b*L).
        L=100
        z=sum((Q(mobius(j)**2,j*j) for j in range(1,L+1)),Q(0))
        for a,b in ((1,1),(1,2),(2,3),(1,4),(2,6),(3,5)):
            g=gcd(a,b); x,y=a//g,b//g
            direct=sum((Q(mobius(x*j)*mobius(y*j),x*y*j*j) for j in range(1,L+1)),Q(0))
            k=normalized_balazard_kernel(a,b)
            expected=(k*z,k*(z+Q(1,L)))
            self.assertLessEqual(min(expected),direct+Q(1,x*y*L))
            self.assertLessEqual(direct-Q(1,x*y*L),max(expected))

    def test_invalid(self):
        for n,H,J in ((1,4,None),(3,8,None),(4,16,3),(4,16,17)):
            with self.assertRaises(ValueError):certify_energy(n,H,J)
        with self.assertRaises(ValueError):weighted_period_tail([],0)
        with self.assertRaises(ValueError):weighted_period_tail([1],-1)


if __name__=='__main__':unittest.main()
