# Weil–Suzuki: spectral questions and a conditional implication

Let $W$ be the Weil distribution for the Riemann zeta function, $\widetilde v(x)=\overline{v(-x)}$ and $Q_W(v)=W(v*\widetilde v)$. The classical Weil positivity criterion supplies nonnegativity for suitable test functions under RH. The project concerns the full localized closed form on $L^2(-a,a)$ and its Friedrichs realization $A_a$, not a finite matrix or the compact screw-function operator. The exact form, normalization, domain and bibliographic version must be reconstructed independently. The historic Suzuki identifier is a related literature lead, not a certified match to every cited proposition.

For C03 the fixed bump is $\phi(x)=\exp[-1/(1-100x^2)]$ if $|x|<1/10$, and zero otherwise. Use the Möbius-weighted packet in [the index](../RESULTS.md). The fact that these particular tests are positive under RH cannot establish the converse or unconditional positivity.

For N08, consider the compressed translations $T_df(x)=1_I(x)1_I(x+d)f(x+d)$ on $I=(-a,a)$. For a finite sequence $d_1,\ldots,d_r$, let $s_0=0$, $s_j=d_1+\cdots+d_j$. Successive substitutions show that the product translates by $s_r$ on $\bigcap_j(I-s_j)$, an interval of length $(2a-\max s_j+\min s_j)_+$. For closed words $s_r=0$ with steps $d_i=\pm\log n_i$ for prime powers $n_i$, the candidate series is

$$C(a)=2a+\sum_{r\ge1}\frac1{r!}\sum_{w\text{ closed}}\left(\prod_i\frac{\Lambda(n_i)}{\sqrt{n_i}}\right)(2a-\max s_j+\min s_j)_+.$$

For fixed a only finitely many steps have nonzero contributions, and comparison with the exponential series proves absolute convergence. This elementary geometry does not identify the residue $R(a)$ of the full heat trace. In particular one cannot split exponentials of noncommuting operators as if they were scalars.

## Conditional min–max implication C05 → N09

Assume: the full localized operators are lower bounded with compact resolvent; zero extension embeds smaller form domains isometrically in the larger domain and preserves their quadratic forms; and the weak unique-continuation property in C05 holds for the larger operator. Min–max gives $\lambda_j(b)\le\lambda_j(a)$. If equality holds at $\lambda$, extend the span of the first j eigenvectors at a by zero. Every vector in that span has Rayleigh quotient at most $\lambda$. The larger operator has at most j−1 eigenvalues strictly below $\lambda$, so a nonzero vector in the span is orthogonal to that low spectral subspace. Its Rayleigh quotient is at least $\lambda$; equality forces its spectral expansion to be supported at eigenvalue $\lambda$. It vanishes on the collar $(a,b)$, contradicting unique continuation. This implication is conditional; it does not prove unique continuation or positivity of the spectrum.

## H1-B: rough boundary mapping candidate

The historical M089/M090 route uses $M=\log\langle D\rangle$ on $\mathbb R^d$, a graph shear $\Phi(x',t)=(x',t+g(x'))$ with $g\in C^1_c$, $U f=f\circ\Phi$, and a concave modulus $\omega$ of $\nabla g$. The proposed sufficient condition involves

$$D_\omega(h)=\int_0^{Ch}\frac{\omega(t)}t dt+\omega(h)\log(e/h)+h\int_h^1\frac{\omega(t)}{t^2}dt+h,\qquad \int_0^{1/(2C)}D_\omega(h)^2\frac{dh}{h^2}<\infty.$$

The candidate says $UMU^{-1}-M$ is L² bounded and its compression to the half-space acts boundedly on intrinsic $H^s$ for $0\le s\le1/2$. The proposed proof freezes the derivative of the shear and uses cancellation of equal kernel masses plus estimates on the remainder. The geometric estimate and the further domain-identification steps require independent review; no boundary regularity theorem is established here.
