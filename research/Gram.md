# Gram matrices: elementary reconstruction and research targets

This note re-derives finite identities; it does not reproduce historical manuscripts. The harder claims are hypotheses for review, not established results. See [the index](../RESULTS.md) and [references](../REFERENCES.md).

## Authentic cell model

Let $f_n(x)=\{1/(nx)\}-\{1/x\}/n$ for integers $n\ge2$ and $0<x<1$. If $1/(j+1)<x<1/j$, write $1/x=j+t$ with $0<t<1$. Dividing $j$ by $n$ shows that $f_n(x)=r_n(j)=(j\bmod n)/n$. The length of the cell is $w_j=1/[j(j+1)]$.

For $r(j)=(r_2(j),\ldots,r_N(j))^T$, define $G=\sum_{j\ge1}w_jr(j)r(j)^T$ and $F_J=\sum_{j\le J}w_jr(j)r(j)^T$. The difference is positive semidefinite and every entry is at most $1/(J+1)$ by telescoping. Its spectral norm is at most $(N-1)/(J+1)$ by bounding the Euclidean norm of $r(j)$. These estimates are not uniform lower bounds on the smallest eigenvalue of $F_J$.

**Independence:** if $\sum_{n=2}^N c_n r_n(j)=0$ for $1\le j\le N$, the value at $j=1$ yields $\sum c_n/n=0$. Subtract successive values at $j$ and $j-1$ to obtain $\sum_{n\mid j,n\ge2}c_n=0$. Induction gives $c_2=\cdots=c_N=0$. Hence $F_J$ is positive definite for $J\ge N$, and so is $G$.

Set $b=\sum w_jr(j)$, $c=G^{-1}b$, $p_J=\sum_{j\le J}w_jr(j)$ and $a=F_J^{-1}p_J$. To compute $b_n$, let $J=nK$ and $u_j=j\bmod n$. Summation by parts gives $\sum_{j=1}^J u_j/[j(j+1)]=\sum_{j=1}^J(u_j-u_{j-1})/j-u_J/(J+1)=H_J-H_K$, where $H_J$ is the Jth harmonic number, since $u_j-u_{j-1}=1-n1_{n\mid j}$ and $u_J=0$. Taking $K\to\infty$ gives $b_n=\log(n)/n$. The coefficients $c$ minimize the full squared distance of 1 to the span of the $f_n$. Do not identify them with $a$.

### Exact signed-tail identity (C05)

Let $t=\sum_{j>J}w_j(1-r(j)^Ta)r(j)$. Using $F_Ja=p_J$, we get $b-Ga=t$, hence

$$c-a=G^{-1}t,\qquad \|c-a\|_G^2=t^TG^{-1}t.$$

C05 asks for a uniform $O(N^{-1})$ norm bound with $J=N^2$. Evaluating an auxiliary finite matrix at a larger horizon can help estimate the tail but cannot change $a$. The tests check an exact finite analogue of the identity.

### Schur complement (C02)

Write the Gram matrix through $2N$ as $\begin{pmatrix}A&B\\B^T&D\end{pmatrix}$, with $A=G_N$, and split $b=(b_0,b_1)$. Put $S=D-B^TA^{-1}B$, $v=b_1-B^TA^{-1}b_0$, $\Delta=v^TS^{-1}v$. Completing the square gives the gain in squared projection distance $\Delta$. For any nonzero $w$, Cauchy–Schwarz applied to $S^{1/2}w,S^{-1/2}v$ gives $(w^Tv)^2/(w^TSw)\le\Delta$. There is no general positive lower bound: choose $w$ perpendicular to $v$. The conjecture requires the specific Möbius vector, not an optimized one.

### Periodic covariance (C03/C04)

For a uniform integer $j$ modulo $\operatorname{lcm}(m,n)$, let $g=\gcd(m,n)$. Conditional on $j\bmod g=s$, the two residue quotients are independent and uniform by the Chinese remainder theorem. Both conditional expectations have dependence $s/m$ and $s/n$. Thus

$$\operatorname{Cov}(r_m,r_n)=\frac{g^2-1}{12mn}.$$

Here the variance of the uniform residue $s=0,\ldots,g-1$ is $(g^2-1)/12$. Since $\sum_{d\mid g}J_2(d)=g^2$, for any finite coefficient vector

$$W(c)=\sum_{d=2}^N\frac{J_2(d)}{12d^2}\left(\sum_{k\le N/d}\frac{c_{dk}}k\right)^2.$$

If $T_d=\sum_k c_{dk}/k$, then $c_d=\sum_k\mu(k)T_{dk}/k$ by the divisor convolution of $\mu$ with 1. This also proves positive definiteness of the variance matrix on indices 2 through N: vanishing of the sum forces every $T_d=0$, hence every $c_d=0$. A counterexample to a *logical implication*, not to C03: the vector (1,−3,2) on indices 2,3,4 has both sums $\sum c_n$ and $\sum c_n/n$ equal to 0, but strictly positive variance. Scaling it makes variance arbitrarily large without changing either moment. This does not prove that the actual minimizer has large variance.

## Affine Gram: exact structure behind the profinite candidate

Write $I_{a,b}=[(b-1)/a,b/a)$ for positive integer $a$ and $1\le b\le a$. For the interval kernel $K_{ab,cd}=\gcd(a,c)|I_{a,b}\cap I_{c,d}|$, use the divisor identity $\gcd(a,c)=\sum_{e\mid a,e\mid c}\varphi(e)$. A Gram representation is given by vectors with coordinate $e$ equal to $\sqrt{\varphi(e)}1_{I_{a,b}}$ if $e\mid a$, and zero otherwise, in a direct sum of copies of $L^2(0,1)$. Each vector has norm one. In any nonzero finite linear combination, take the largest scale a having a nonzero coefficient. Coordinate e=a receives no contribution from smaller scales and no larger scale with nonzero coefficient. The intervals at scale a are disjoint up to endpoints, so that coordinate cannot vanish. This proves strict positive definiteness for every finite set of distinct labels.

For positive integer d and integer $0\le q<d$, the map $(a,b)\mapsto(da,qa+b)$ sends $I_{a,b}$ to $(q+I_{a,b})/d$. The gcd multiplies by d and overlap length divides by d, so the entire finite Gram matrix is unchanged. Lexicographic order and strict inequality of scales are preserved. Enlarging the predecessor set can only decrease squared distance to its span. Thus, if $B'\in[1,dA]$ represents the same residue modulo A as B, write $B'=qA+B$ and obtain

$$P_{dA}(B')\le P_A(B),\qquad Q_{dA}(B')\le Q_A(B).$$

This yields monotonicity on factorial chains and an average comparison on multiples of A, because each residue B has d representatives. The limit of the nonnegative pivots exists along a factorial chain. What remains difficult is proving that the average can be made arbitrarily small, and then connecting these pivots to the authentic fractional-part Gram at a growing scale. Neither follows merely from monotonicity. The tests include finite nested-pivot comparisons as a sanity check.

## Historical research candidates (proofs not included)

**H1-A: profinite Gram (M084–M085).** Define $I_{a,b}=[(b-1)/a,b/a)$ for $1\le b\le a$, with kernel $K_{ab,cd}=\gcd(a,c)|I_{a,b}\cap I_{c,d}|$. Let $P_A(B)$ be the squared residual of the cell $(A,B)$ against its lexicographic predecessors and $Q_A(B)$ against all smaller scales only. The candidate asserts that for every $\epsilon>0$ some integer $D$ satisfies $A^{-1}\sum_B Q_A(B)<\epsilon$ for every multiple $A$ of $D$. The proposed consequences include almost-everywhere vanishing of $\inf_j P_{j!}(B_{j!}(z))$ for additive Haar measure on the profinite integers and decay in moving averages of $n^2h_n/\log n$, with $h_n=\operatorname{dist}^2(f_n,\operatorname{span}(f_2,\ldots,f_{n-1}))$. The project invokes multiplicative chaos and an approximation linking the two Gram models. Audit the common coefficients, aliasing, and uniformity; finite affine kernels do not prove this. Do not infer pointwise vanishing at every n.

**H1-C: Gram–zeta (M089).** The historical approach uses a periodic-mean-constrained minimizer (constraint $\beta^Tc=1$, objective $c^TGc$), not the constant-approximation minimizer. With $\beta_n=(n-1)/(2n)$, its coefficient vector is $G^{-1}\beta/(\beta^TG^{-1}\beta)$, by Cauchy–Schwarz. The manuscript proposes finite-section exclusions of false candidate zero multisets via a model-space distance. The nontrivial Mellin-space transfer and certificate are not included. It does not claim a new zero-free region.

**H1-D: variance barrier (M090).** The reported analytic candidate is $W(c_N)\ge C_\kappa N^\kappa$ for all sufficiently large $N$ and each $0<\kappa<1/20$. If proved, this contradicts C04. The endpoint exponent is not claimed. Inspect the actual minimizing vector, the resonance count and the uniform estimates; the elementary divisor formula above alone is not a proof.

**H1-E: rational prefix certificates (M090).** The historical proposal develops signed-tail enclosures at an auxiliary horizon for C05. The exact identity in this note is a useful starting point. A finite certificate does not show that $N\|c-a\|_G$ stays bounded as N grows.

## Rational enclosure of the infinite energy (fixed N)

This release implements a constructive fixed-dimension bound, not a proof of C05. Let $H\ge J\ge N$, keep $a=F_J^{-1}p_J$ fixed, and compute $F_H,p_H$ exactly. The following periodic summation argument controls the omitted infinite cells without approximating them by a finite matrix.

For any real periodic sequence $s_j$ of period $L$, denote its period mean by $m$. Let $D_k=\sum_{i=1}^k(s_{H+i}-m)$; $D_L=0$ and the partial sums repeat. Write $D_-$ and $D_+$ for their minimum and maximum, including $D_0=0$. Abel summation, with $w_j=1/[j(j+1)]$, gives

$$\sum_{j>H}w_js_j=\frac{m}{H+1}+\sum_{k\ge1}(w_{H+k}-w_{H+k+1})D_k.$$

The coefficients in the second sum are nonnegative and sum to $w_{H+1}$. Consequently its value is between $D_-w_{H+1}$ and $D_+w_{H+1}$. For rational periodic values the entire enclosure is rational. Apply this separately to $r_i$ and $r_ir_k$, of periods $i$ and $\operatorname{lcm}(i,k)$ respectively. No common period of all coordinates is needed. Obtain intervals for each entry of $b-p_H$ and $G-F_H$, then propagate their signs to enclose $t=b-Ga$ coordinatewise. Write $t=z+u$ with $|u_i|\le e_i$ for rational center and radius vectors $z,e$.

Let $F=F_H$ and $x=F^{-1}z$. Since $G\succeq F\succ0$, inversion reverses the positive-definite order. Expanding $t^TF^{-1}t$ yields the upper bound

$$t^TG^{-1}t\le z^Tx+2\sum_i e_i|x_i|+\sum_{i,k}e_i e_k|(F^{-1})_{ik}|.$$

For $x\ne0$, Cauchy–Schwarz in the $G$ inner product gives a lower bound. If $B$ is the rational upper endpoint for $x^TGx$ obtained by multiplying each interval for $G-F$ by $x_ix_k$ (taking account of the sign), then

$$t^TG^{-1}t\ge \frac{\max(0,|x^Tz|-\sum_i |x_i|e_i)^2}{B}.$$

For $x=0$ use zero as a lower bound. These enclose the **true infinite energy** $\|c-a\|_G^2$ by the signed-tail identity. For each fixed $N,J$, the interval width tends to zero as $H\to\infty$: the period discrepancies are fixed, the radii tend to zero, $F_H\to G\succ0$, and $x\to G^{-1}t$. When $t\ne0$ both bounds tend to the energy; when $t=0$ the nonnegative upper bound tends to zero. This argument supplies no uniform rate as $N$ grows, because periods, coefficients and inverse norms depend on $N$.

Run `python -m experiments.certified_gram 5 --horizon 400` from the root. The command uses $J=N^2$ and outward-rounded decimal output of the exact rational endpoints, without square roots. The code is intentionally a small-dimension reference, not an optimized large-scale solver. The independent tests also compare periodic tail intervals to monotone integral bounds and compare energy intervals to projection-minimum bounds.
