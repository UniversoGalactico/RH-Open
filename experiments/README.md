# Finite exact checks / Comprobaciones finitas

Run from the repository root with Python 3.10+:

```sh
python -m experiments.exact_checks
python -m unittest discover -s tests -v
```

No pip install, network connection, paid account, or GPU is required. All computations use `fractions.Fraction` or integers. These utilities are newly written for this edition, not copied historical verifiers.

- **Gram prefix:** cell values and rational weights give a finite prefix of the authentic infinite matrix. The omitted tail is bounded entrywise by `1/(J+1)`. Positive pivots at tested dimensions are not a bound on the inverse as dimension grows.
- **Affine Gram:** exact GCD–overlap kernel and positive pivots; refinement preserves the kernel for the same embedded finite family. Does not prove profinite almost-sure convergence.
- **Variance:** compare the direct kernel `(gcd(m,n)^2-1)/(12*m*n)` with the divisor expression `sum J2(d)*Q_d^2/(12*d^2)`, where `Q_d=sum c[d*k]/k`. The identity follows from `sum_(d|g) J2(d)=g^2`, excluding `d=1`. The inverse is finite Möbius inversion. It applies to arbitrary vectors and does not settle the special minimizing vector's asymptotics.
- **Balazard:** compare two finite formulas for the coordinate of `S_M` divided by `sqrt(d(d+1))`. Interchanging finite divisor sums gives `m(floor(M/(d+1)))/(d+1)-m(floor(M/d))/d`. This does not establish a correlation rate.

Tests also cover singular matrices, invalid input, edge conditions, refinement, and a moment-null perturbation of positive variance. A finite check establishes only its stated finite domain. Do not use a PASS as mathematical peer review.

Additional independent controls in `tests/test_derivations.py` enumerate periodic residues for covariance, check prefix positive definiteness at the minimum sufficient horizon, and verify the signed-tail identity at finite auxiliary horizons with rational linear solves. The finite controls do not compute the infinite minimizer. The separate certificate below encloses its energy difference from a fixed prefix minimizer.
The affine nested-pivot test checks a finite consequence of the dilation embedding on small scales, not almost-sure vanishing.

## Fixed-dimension infinite Gram enclosure

```sh
python -m experiments.certified_gram 5 --horizon 400
```

For the C05 prefix $J=N^2$, this command computes rational lower and upper bounds on the **infinite** squared energy error. `--horizon` only changes the auxiliary evaluation horizon. The proof is in [Gram](../research/Gram.md). The CLI limits dimensions to 2–12 and horizon to 2000 because exact rational elimination can be expensive. Its printed decimal endpoints are rounded outwards; use `certify_energy` for the exact fractions. The interval contracts at fixed dimension as the auxiliary horizon goes to infinity, not necessarily monotonically and not uniformly in N.

The new tests compare periodic enclosures against independently bounded residue series, and compare fixed-dimension energy enclosures against projection-minimum estimates. They also check rational entries and positive pivots of the normalized Balazard correlation kernel and compare them to finite divisor-series intervals. The tests do not prove any rate of convergence.
