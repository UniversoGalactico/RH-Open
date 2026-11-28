"""Independent finite controls for selected public derivations."""
import unittest
from fractions import Fraction as Q
from math import lcm, gcd
from experiments.exact_checks import affine_pivot, prefix_gram, ldlt_pivots, finite_tail_check, solve_positive, variance_direct


class DerivationTests(unittest.TestCase):
    def test_periodic_covariance_independent_enumeration(self):
        for m in range(2,13):
            for n in range(2,13):
                L=lcm(m,n)
                x=[Q(j%m,m) for j in range(L)]
                y=[Q(j%n,n) for j in range(L)]
                direct=sum(a*b for a,b in zip(x,y))/L-sum(x)*sum(y)/L**2
                self.assertEqual(direct,Q(gcd(m,n)**2-1,12*m*n))

    def test_prefix_independence_at_n(self):
        for n in range(2,16):
            self.assertEqual(len(ldlt_pivots(prefix_gram(n,n))),n-1)

    def test_finite_tail_energy(self):
        for n in range(2,9):
            for extra in (1,4,12):
                self.assertGreaterEqual(finite_tail_check(n,n*n,n*n+extra),0)

    def test_nested_affine_pivots(self):
        for A in range(1,4):
            for B in range(1,A+1):
                p=affine_pivot(A,B)
                q=affine_pivot(A,B,earlier_scales_only=True)
                self.assertTrue(0<p<=q<=1)
                for shift in range(2):
                    self.assertLessEqual(affine_pivot(2*A,shift*A+B),p)
                    self.assertLessEqual(affine_pivot(2*A,shift*A+B,earlier_scales_only=True),q)

    def test_solver_known_and_invalid(self):
        self.assertEqual(solve_positive([[2,1],[1,2]],[3,3]),[1,1])
        with self.assertRaises(ValueError):solve_positive([[1,1],[1,1]],[1,1])
        with self.assertRaises(ValueError):solve_positive([[1]],[1,1])
        with self.assertRaises(ValueError):finite_tail_check(3,9,9)

    def test_moment_null_variance_scales(self):
        base={2:Q(1),3:Q(-3),4:Q(2)}
        for s in (-3,1,5):
            v={n:s*c for n,c in base.items()}
            self.assertEqual(sum(v.values()),0)
            self.assertEqual(sum(c/n for n,c in v.items()),0)
            self.assertEqual(variance_direct(v),s*s*variance_direct(base))


if __name__=='__main__':unittest.main()
