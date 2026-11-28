# Research index

The 22 entries below are new summaries of questions in the private M059–M090 research archive. The historical labels describe what that project reported, not this edition’s conclusions. All 22 original questions remain marked as unverified historical questions in the machine-readable catalog. This does not negate the separate reconstructed arguments in the research notes: the qualitative Balazard limit is weaker than C1, and the reconstructed C2 spectral correction is a proposed refutation pending independent review. These summaries are not substitutes for the original technical contracts; where a definition is incomplete, reconstruct it from the cited literature before attempting a proof. No priority, peer review or proof of RH is claimed.

| ID | Topic | Historical label |
|---|---|---|
| A01-F01 | [Ehm: first correction](research/Ehm.md) | PROOF_CANDIDATE |
| A01-F02 | [Ehm: fixed Fourier modes](research/Ehm.md) | OPEN |
| A01-F03 | [Ehm: signed spectral tail](research/Ehm.md) | OPEN |
| A01-F04 | [Ehm: primitive rays](research/Ehm.md) | CONDITIONAL_TRANSFER_CANDIDATE |
| A01-F05 | [Ehm: bilinear short windows](research/Ehm.md) | OPEN |
| A02-C01 | [Gram: incremental pivot](research/Gram.md) | REFUTATION_CANDIDATE |
| A02-C02 | [Gram: alignment with Möbius](research/Gram.md) | OPEN |
| A02-C03 | [Gram: moments of the global minimizer](research/Gram.md) | OPEN |
| A02-C04 | [Gram: periodic variance](research/Gram.md) | REFUTATION_CANDIDATE |
| A02-C05 | [Gram: quadratic prefix](research/Gram.md) | OPEN |
| A03-C01 | [Weil–Suzuki: heat trace](research/Weil-Suzuki.md) | PROOF_CANDIDATE |
| A03-C02 | [Weil–Suzuki: parity counts](research/Weil-Suzuki.md) | REFUTATION_CANDIDATE |
| A03-C03 | [Weil: Möbius test packets](research/Weil-Suzuki.md) | CONDITIONAL_ON_RH_CANDIDATE |
| A03-C04 | [Weil–Suzuki: heat residue](research/Weil-Suzuki.md) | PROOF_CANDIDATE |
| A03-C05 | [Weil–Suzuki: unique continuation](research/Weil-Suzuki.md) | PROOF_CANDIDATE |
| A03-N08 | [Weil–Suzuki: closed-walk residue](research/Weil-Suzuki.md) | PROOF_CANDIDATE |
| A03-N09 | [Weil–Suzuki: strict spectral monotonicity](research/Weil-Suzuki.md) | PROOF_CANDIDATE |
| A04-C1 | [Balazard: correlations](research/Balazard.md) | CONDITIONAL_TRANSFER_CANDIDATE |
| A04-C2 | [Balazard: spectral extremes](research/Balazard.md) | REFUTATION_CANDIDATE |
| A04-C3 | [Balazard: rational slopes](research/Balazard.md) | PROOF_CANDIDATE |
| A04-C4 | [Weil–Suzuki: pre-threshold ground state](research/Weil-Suzuki.md) | PROOF_CANDIDATE |
| A04-C5 | [Ehm: second correction](research/Ehm.md) | PROOF_CANDIDATE |

## A01-F01 — Ehm: first correction
Does P₁(N) tend to zero? P₁ is the arithmetic correction defined in the Ehm section.

**Review target:** A candidate logarithmic saving of order (log N)^(-1/4) was reported. Check the double zero of the Dirichlet series at 1 and uniform summation over m.

## A01-F02 — Ehm: fixed Fourier modes
For every fixed nonzero integer r, does F_N(r) tend to zero?

**Review target:** A single frequency does not settle the universal quantifier.

## A01-F03 — Ehm: signed spectral tail
Does lim_{H→∞} limsup_{N→∞} |Σ_{r>H} d(r) Im F_N(r)/r| = 0?

**Review target:** The order of the limits is essential; fixed-N convergence is insufficient.

## A01-F04 — Ehm: primitive rays
For each fixed 1<u<v, does |R_B(u,v)| ≤ C B^(1−δ) hold with C,δ>0 independent of B?

**Review target:** The historical Mellin route proposes O(B^(3/4+ε)) under the assumed zero-free half-plane Re s>7/8. No proof of that premise is supplied.

## A01-F05 — Ehm: bilinear short windows
For every fixed θ in (7/9,1) and every fixed real smooth W supported in [0,2], does D_N(θ,W) tend to zero?

**Review target:** Fourier separation is a useful reduction, not cancellation. Keep W fixed and preserve the full θ interval.

## A02-C01 — Gram: incremental pivot
Do positive constants c,C exist such that c log(n)/n² ≤ h_n ≤ C log(n)/n² for all sufficiently large n?

**Review target:** The profinite candidate predicts vanishing normalized pivots in a uniform-window average; if proved, it refutes the lower bound.

## A02-C02 — Gram: alignment with Möbius
Eventually for every N, is Δ_N>0 and (wᵀv)²/(wᵀSw) ≥ κΔ_N for some fixed κ>0?

**Review target:** Use the original Schur block and w=(μ(N+1),…,μ(2N)); a positive Δ_N does not control the angle.

## A02-C03 — Gram: moments of the global minimizer
For c*=G_N⁻¹b, is |Σc*_n−3|+|Σc*_n/n−1|=O(1/log N)?

**Review target:** A perturbation may preserve both moments but change variance. This is a question about the actual optimizer.

## A02-C04 — Gram: periodic variance
Is W_N=(c*)ᵀV c*=O(log(N+1))?

**Review target:** A historical candidate gives W_N ≥ C_κ N^κ eventually for each 0<κ<1/20; independent validation is missing.

## A02-C05 — Gram: quadratic prefix
With a the minimizer using exactly N² cells, is ||a−c*||_G ≤ C/N eventually?

**Review target:** Gram.md reconstructs the exact signed-tail reduction and implements a fixed-dimension rational enclosure. Increasing the minimizer horizon changes the question.

## A03-C01 — Weil–Suzuki: heat trace
Is a↦Tr(exp(−2A_a)) continuously differentiable for every a>0, including prime-power thresholds?

**Review target:** A finite matrix trace or a derivative of one Rayleigh quotient cannot settle the infinite trace.

## A03-C02 — Weil–Suzuki: parity counts
For all a>0 and E∈ℝ, is |N_a^+(E)−N_a^−(E)|≤1, counting eigenvalues strictly below E with multiplicity?

**Review target:** The historical refutation is not reproduced here. Local Sturm comparison does not automatically extend to nonlocal operators.

## A03-C03 — Weil: Möbius test packets
For all integers N≥2, is Q_W(v_N)≥0, where v_N(x)=Σ_{n≤N} μ(n)n^(-1/2) φ(x−log n) and φ is specified in the Weil–Suzuki note?

**Review target:** Conditional on RH, the classical Weil criterion gives nonnegativity. No unconditional conclusion is obtained here.

## A03-C04 — Weil–Suzuki: heat residue
For all a>0, does R(a)=lim_{t↓1}(t−1)Tr(exp(−tA_a)) exist, finite and positive, with finite one-sided derivatives and positive jump R′_+−R′_- at a=log(p^k)/2?

**Review target:** A closed-walk representation is a candidate; the spectral limit is the hard step.

## A03-C05 — Weil–Suzuki: unique continuation
Must an eigenfunction of the full A_a that vanishes almost everywhere on a nonempty open subinterval vanish everywhere almost everywhere?

**Review target:** Do not discard arithmetic translations in the eigenvalue equation on the zero interval.

## A03-N08 — Weil–Suzuki: closed-walk residue
Is R(a)=2C(a) for every a>0, with C(a) the closed-walk series defined in the Weil–Suzuki note?

**Review target:** The geometry of finite translation words is exact; identifying the trace residue needs a separate argument.

## A03-N09 — Weil–Suzuki: strict spectral monotonicity
For all 0<a<b and all j≥1, is λ_j(A_b)<λ_j(A_a), with multiplicities?

**Review target:** A conditional min–max derivation from unique continuation is supplied; the premise must be checked.

## A04-C1 — Balazard: correlations
For fixed positive integers a,b and each ε>0, is |⟨S_{aK},S_{bK}⟩−C(a,b)|=O_{a,b,ε}(K^(−1/8+ε))?

**Review target:** The qualitative limit is reconstructed in Balazard.md. The historical candidate gives K^(−1/5+ε) under Z(7/8); no independent verification of the rate, transfer or premise.

## A04-C2 — Balazard: spectral extremes
For the arithmetic matrix C(a,b) on 1≤a,b≤N, are λ_min comparable to 1/log(2N) and λ_max comparable to sqrt(log(2N))?

**Review target:** A spectral correction is reconstructed in Balazard.md: the proposed orders are (log log N)^(-2) and (log log N)^2. Review the proof independently; finite experiments do not establish these orders.

## A04-C3 — Balazard: rational slopes
Does M(q)=φ_Euler(q)^(-1)Σ_{q<p≤2q,gcd(p,q)=1} B(p,q) have a finite limit through all integer denominators q→∞?

**Review target:** Review the exact cotangent formula, denominator averaging, and existing literature before claiming novelty.

## A04-C4 — Weil–Suzuki: pre-threshold ground state
For every 0<a<log(2)/2, is the lowest eigenvalue simple with a strictly positive even real eigenfunction, and is λ₁(A_a)−log(1/a) strictly increasing?

**Review target:** An internal candidate proof was reported. Finite discretizations alone cannot establish it.

## A04-C5 — Ehm: second correction
For all N≥3, does |P₂(N)|≤C(log N)^(-1/4) hold?

**Review target:** A candidate O(1/log N) bound was reported; neither correction by itself proves RH.
