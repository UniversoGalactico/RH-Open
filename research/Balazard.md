# Balazard: arithmetic correlations and autocorrelation slopes

The literature identifiers in [References](../REFERENCES.md) are starting points. Verify definitions and normalization in the original papers before using the research questions. This edition reconstructs a finite coordinate identity and a qualitative correlation limit using the classical prime number theorem; no power-saving rate or novelty is certified.

Put $m(x)=\sum_{n\le x}\mu(n)/n$. For positive integers $M,d$, the normalized coordinate used in the archive is

$$u_{M,d}=\frac{m(\lfloor M/(d+1)\rfloor)}{d+1}-\frac{m(\lfloor M/d\rfloor)}d.$$

It equals $\sum_{k\le M,d+1\mid k}\mu(k/(d+1))/k-\sum_{k\le M,d\mid k}\mu(k/d)/k$ by substituting $k=(d+1)n$ and $k=dn$. It vanishes for $d>M$. The coordinate convention is $\sqrt{d(d+1)}u_{M,d}$. The experiments compare both finite expressions.

For the historical correlation model, let $r=ab/\gcd(a,b)^2$ and define

$$C(a,b)=\frac{\zeta(2)}{\zeta(4)}\frac{\mu(r)}r\prod_{p\mid r}(1+p^{-2})^{-1}.$$

The candidate rate for correlations of the original $S_M$ is in the index. The following derivation defines the vectors and establishes the qualitative limit, not the proposed rate. The finite matrix $[C(a,b)]$ is not the primal Gram matrix from [Gram.md](Gram.md). Treat the spectral asymptotic as a separate question.

For the rational-slope branch, define $A(\lambda)=\int_0^\infty\{\lambda t\}\{t\}t^{-2}dt$ for $\lambda>0$, and $B(p,q)=\lim_{h\downarrow0}[A(p/q+h)-A(p/q-h)]/(2h)$ for coprime positive integers p,q. The original study of multiplicative fractional-part autocorrelation provides a route through cotangent sums. A singular even term cancels in the symmetric difference; this does not itself imply a limiting mean. The question is about all q, not only prime denominators. Reconstruct the exact cotangent identity and its error estimates before assigning a limiting constant.

## Reconstructed qualitative correlation limit (T0)

Use the space $L^2((0,\infty),dt/t^2)$. Let $E_d=\sqrt{d(d+1)}1_{[d,d+1)}$ for $d\ge1$; these vectors are orthonormal. Following Balazard (2018), section 2 and Proposition 6 ([primary source](https://arxiv.org/abs/1812.04309)), set $\psi_d=d(d-1)1_{[d-1,d)}-d(d+1)1_{[d,d+1)}$, with the first term omitted at $d=1$. Put $S_K=\sum_{k\le K}k^{-1}\sum_{d\mid k}\mu(k/d)\psi_d$. Interchange the finite sums to obtain the coordinate formula at the top of this note. The qualitative limit below reconstructs historical T0 using these definitions; it is not claimed to be new.

Write $A_d=m(K/d)$ and $B_d=m(K/(d+1))$. The coefficient of $E_d$ in $S_K$ equals

$$-\frac{A_d}{\sqrt{d(d+1)}}-\sqrt{\frac d{d+1}}(A_d-B_d).$$

The first part tends to zero in squared norm by dominated convergence: the classical prime number theorem in the form $m(x)\to0$ gives boundedness of $m$, and $\sum_{d\ge1}1/[d(d+1)]=1$.

For the second part, separate indices at $d=\sqrt K$. For $d\le\sqrt K$, the number of integers in $(K/(d+1),K/d]$ is at most $K/[d(d+1)]+1$. Each reciprocal is at most $(d+1)/K$. Thus $|A_d-B_d|\le 1/d+(d+1)/K\le3/d$ for $1\le d\le\sqrt K$. Each fixed coordinate tends to zero by the same prime number theorem, so this part tends to zero in squared norm by summability of $9/d^2$.

For $d>\sqrt K$ the interval contains at most one integer $n$. Such indices are exactly $d=\lfloor K/n\rfloor>\sqrt K$. Distinct such integers have distinct indices, and $A_d-B_d=\mu(n)/n$. Replacing the factor $\sqrt{d/(d+1)}$ by one has squared error tending to zero, since its maximum deviation tends to zero and $\sum n^{-2}<\infty$. We have therefore approximated $S_K$ in norm by the sparse vector

$$T_K=-\sum_{\lfloor K/n\rfloor>\sqrt K}\frac{\mu(n)}nE_{\lfloor K/n\rfloor}.$$

The vectors $T_K$ are uniformly bounded; their parts with $n>D$ have norm at most $(\sum_{n>D}n^{-2})^{1/2}$. For fixed positive integers $a,b$ and fixed $n,m$, the floors of $aK/n$ and $bK/m$ agree eventually exactly when $a/n=b/m$. First restrict both sparse vectors to indices $n,m\le D$, take $K\to\infty$, and then take $D\to\infty$ using the uniform tail estimate and Cauchy–Schwarz. This gives

$$\lim_{K\to\infty}\langle S_{aK},S_{bK}\rangle=\sum_{a/n=b/m}\frac{\mu(n)\mu(m)}{nm}.$$

Write $a'=a/\gcd(a,b)$, $b'=b/\gcd(a,b)$. The solutions are $(n,m)=(a'j,b'j)$, $j\ge1$. If $r=a'b'$ is not squarefree, all products vanish. Otherwise the product is $\mu(r)\mu(j)^2$ when $\gcd(j,r)=1$, and zero otherwise. The absolutely convergent Euler product over primes gives the formula $C(a,b)$ stated above, since $\sum \mu(j)^2/j^2=\zeta(2)/\zeta(4)$. No power-saving rate follows from the dominated-convergence argument.

Strict positive definiteness of $C$ on any finite set of distinct positive integer labels also follows directly: in $\ell^2(\mathbb Q_{>0})$, assign label $a$ the vector with coordinates $\mu(n)/n$ at $a/n$, and zero elsewhere. Its pairwise inner products are exactly $C(a,b)$. In a nonzero finite linear combination, the largest label with nonzero coefficient contributes that coefficient at its own coordinate; smaller labels cannot contribute there. Hence the vectors are independent. This proves strict positivity, not a dimension-uniform spectral bound. The exact tests check the rational kernel normalized by $\zeta(2)/\zeta(4)$, not the limiting rate.

## Reconstructed spectral correction (C2)

The historical M060 argument proposed the orders $(\log\log N)^2$ and $(\log\log N)^{-2}$ for the largest and smallest eigenvalues. Here is a separate derivation using a prime cutoff and weighted row bounds, rather than relying on the historical inverse-matrix transfer. The only number-theoretic estimate needed for this part is the classical Mertens estimate $\sum_{p\le y}1/p=\log\log y+O(1)$. Related GCD-matrix results are credited in [References](../REFERENCES.md). No originality or peer review is claimed.

Normalize $K(a,b)=C(a,b)/(\zeta(2)/\zeta(4))$. With $t_p=p/(p^2+1)$, the local factor on exponents $i,j\ge0$ is 1 for $i=j$, $-t_p$ for $|i-j|=1$, and 0 otherwise. Multiplying all these factors gives $K(a,b)$ exactly. Conjugation by the diagonal matrix with entries $(-1)^{\sum_p v_p(a)}$ changes every negative nearest-neighbor factor into $+t_p$ without changing eigenvalues.

**Bounds for every large N.** Choose $y=(\log N)^4$. Factor each integer $n\le N$ into its part supported on primes at most $y$ and its part supported on primes greater than $y$. This embeds the index set into the product of a finite small-prime exponent box and the set of large-prime-supported integers at most N. The conjugated matrix is a principal compression of the tensor product of the two respective kernels.

Each small-prime local matrix has all eigenvalues between $1-2t_p$ and $1+2t_p$ by the row-sum bound on its off-diagonal part. These bounds are positive, even for $p=2$. Products of the lower and upper endpoints therefore bound the corresponding tensor eigenvalues. Since $\log(1\pm2t_p)=\pm2/p+O(p^{-2})$ uniformly in p, Mertens gives products of order $(\log y)^{-2}$ and $(\log y)^2$ respectively.

For the large-prime kernel $B$ on the integers $l\le N$ supported on primes above $y$ (including 1), choose positive weights $w_l=l^{-1/2}$. In a weighted row sum, a changed exponent can increase by one (contribution $t_p p^{-1/2}$) or decrease by one if $p\mid l$ (contribution $t_p p^{1/2}$). Ignoring the restriction that the resulting integer is at most N only increases the nonnegative sum. Thus

$$\sum_m B_{lm}\frac{w_m}{w_l}\le\exp\left(\sum_{p>y}p^{-3/2}+\sum_{p>y,\ p\mid l}p^{-1/2}\right).$$

The first sum is $O(y^{-1/2})$ by comparison with all integers. There are at most $\log N/\log y$ distinct primes above y dividing l, so the second sum is at most $\log N/(\sqrt y\log y)$. Both tend to zero. Since the diagonal equals one, the weighted row sum of $B-I$ is $o(1)$ uniformly. For a symmetric matrix this implies $\|B-I\|_2=o(1)$: apply $2|u_i u_j|\le |u_i|^2w_j/w_i+|u_j|^2w_i/w_j$ to its quadratic form. Hence its eigenvalues lie between $1-o(1)$ and $1+o(1)$. The tensor product and its principal compression now give

$$\lambda_{\min}(K_N)\gg(\log\log N)^{-2},\qquad\lambda_{\max}(K_N)\ll(\log\log N)^2.$$

**Matching bounds.** For large N choose $z=\sqrt{\log N}$ and $L=\lfloor\log\log N\rfloor$. Every number $\prod_{p\le z}p^{e_p}$ with $0\le e_p\le L$ lies below N eventually: its logarithm is at most $Lz\log z=o(\log N)$. The corresponding principal submatrix is the full tensor of local tridiagonal matrices of size $L+1$. Their extreme eigenvalues are $1\pm2t_p\cos(\pi/(L+2))$ (substitution of sine vectors verifies this). Put $c_L=\cos(\pi/(L+2))$. Uniform Taylor expansion and Mertens give

$$\log\prod_{p\le z}(1\pm2t_pc_L)=\pm2c_L\log\log z+O(1).$$

Here $(1-c_L)\log\log z=o(1)$ and $\log z=\tfrac12\log\log N$. Principal-submatrix interlacing therefore supplies the opposite bounds. Combining both arguments and restoring the fixed positive normalization yields

$$\lambda_{\max}(C_N)\asymp(\log\log N)^2,\qquad \lambda_{\min}(C_N)\asymp(\log\log N)^{-2}.$$

These orders contradict both historical C2 scales, subject to independent review of this written reconstruction. They concern the limiting correlation matrix only, not the primal Gram or RH. Finite tests check local factorization and positive definiteness, not this asymptotic proof.
