import unittest
from fractions import Fraction as Q
from experiments.exact_checks import *

class ExactTests(unittest.TestCase):
    def test_mobius(self):
        self.assertEqual([mobius(n) for n in range(1,11)],[1,-1,-1,0,-1,1,-1,0,0,1])
    def test_mobius_convolution(self):
        for n in range(1,101):
            self.assertEqual(sum(mobius(d) for d in divisors(n)),int(n==1))
    def test_cell(self):
        self.assertEqual(cell(3,5),Q(2,3));self.assertEqual(cell(3,6),0)
    def test_prefix_entry(self):
        self.assertEqual(prefix_gram(2,1),[[Q(1,8)]])
    def test_affine_kernel(self):
        self.assertEqual(affine_gram([(1,1),(2,1),(2,2)]),[[1,Q(1,2),Q(1,2)],[Q(1,2),1,0],[Q(1,2),0,1]])
    def test_affine_refinement(self):
        cells=[(1,1),(2,1),(2,2),(3,2)]
        for d in (2,3):
            for q in range(d):
                self.assertEqual(affine_gram(cells),affine_gram([(d*a,q*a+b) for a,b in cells]))
    def test_ldlt_rejects_singular(self):
        with self.assertRaises(ValueError):ldlt_pivots([[1,1],[1,1]])
    def test_ldlt_rejects_asymmetric(self):
        with self.assertRaises(ValueError):ldlt_pivots([[1,2],[3,1]])
    def test_invalid_input(self):
        for fn,args in [(mobius,(0,)),(divisors,(0,)),(cell,(1,1)),(prefix_gram,(2,0)),(affine_gram,([(2,3)],)),(balazard_scaled_coordinate,(0,1))]:
            with self.assertRaises(ValueError):fn(*args)
    def test_variance_one_coordinate(self):
        self.assertEqual(variance_direct({2:Q(1)}),Q(1,16))
    def test_moments_do_not_determine_vector(self):
        # Nonzero perturbation with both sum c and sum c/n zero.
        c={2:Q(1),3:Q(-3),4:Q(2)}
        self.assertEqual(sum(c.values()),0)
        self.assertEqual(sum(x/n for n,x in c.items()),0)
        self.assertGreater(variance_direct(c),0)
    def test_balazard_boundary(self):
        for M in range(1,20):
            self.assertEqual(balazard_scaled_coordinate(M,M),-Q(1,M))
            self.assertEqual(balazard_scaled_coordinate(M,M+1),0)
    def test_finite_grid(self):
        self.assertEqual(check_all(),{'jordan_identity':100,'prefix_dimensions':7,'affine_scales':6,'variance_and_inverse_vectors':1092,'balazard_coordinates':250})

if __name__=='__main__': unittest.main()
