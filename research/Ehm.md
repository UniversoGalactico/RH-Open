# Ehm: arithmetic corrections and bilinear cancellation

Read Werner Ehm’s paper in [References](../REFERENCES.md) for the exact constants and kernel definitions. The statements below are mathematical summaries of the private research questions, not reproduced text or validated extensions of the paper.

For $L=\log N$, use the three fixed constants $a,b,c$ of Ehm’s construction and set

$$\widetilde\nu_N(k)=\mu(k)(1-\log(k)/L)-\frac{a\mu(k)\log k+b\mu(k)+c}{kL}.$$

Write $\nu_{m,N}=\widetilde\nu_N(m)$ for $m\le N$. With Euler totient $\varphi$, von Mangoldt function $\Lambda$, and $\sigma_{-1}(\ell)=\sum_{d\mid\ell}1/d$, use

$$g(\ell)=\Lambda(\ell)+a\frac{\varphi(\ell)}\ell\sum_{p\mid\ell}\frac{\log p}{p-1}-b\frac{\varphi(\ell)}\ell-c\sigma_{-1}(\ell).$$

The first kernel is $R_1(x)=\log x+\gamma-\sum_{k\le x}1/k-(\{x\}-1/2)/x$. The second kernel $R_2$ must be taken from Ehm’s original definition, not an arbitrary square of $R_1$. Define the correction $P_q(N)=L^{-1}\sum_{m\le N}(\nu_{m,N}/m)\sum_{\ell\ge1}g(\ell)R_q(\ell/m)$, with the convergence justified separately. F01 and C5 concern $P_1$ and $P_2$; the complete error includes a separate boundary flow. Candidate savings reported historically are not proved here.

For F02 define $B_N(t)=\sum_{N/t<m\le N}(\nu_{m,N}/m)\sum_{N<n\le mt}\widetilde\nu_N(n)$ and $F_N(r)=\int_1^\infty B_N(t)e^{-2\pi irt}t^{-2}dt$. Verify the convergence prescription before use. F03 uses the divisor count $d(r)$ and the signed weighted tail in [the index](../RESULTS.md). A mode-by-mode bound may fail to control the tail uniformly.

For F04, set $\rho(q)=\prod_{p\mid q}p/(p+1)$ and

$$\mathcal R_B(u,v)=\sum_{B<b\le2B}\sum_{ub<a\le vb,\,(a,b)=1}\frac{\mu(a)\mu(b)}b\rho(ab)\log^3(a/b).$$

A trivial absolute bound is $O_{u,v}(B)$: the inner sum has $O(b)$ terms of magnitude at most $\log^3(v)/b$. The project asks for a power saving. The claimed transfer under a fixed zero-free half-plane remains an unverified conditional route; no external theorem is asserted. A fixed pair of rays is not a uniform estimate over moving rays.

For F05, $H=\lfloor N^\theta\rfloor$ and

$$D_N(\theta,W)=\sum_{N-H<m\le N}\sum_{N<n\le N+H}\frac{\nu_{m,N}\widetilde\nu_N(n)}mW((n-m)/H).$$

Fourier inversion of smooth compactly supported W separates the finite double sum into an integral of two exponential sums. Absolute convergence for fixed N follows from rapid decay of the transform. This elementary observation does not yield a uniform cancellation estimate. The difficult step is to bound the product with the original coefficients and fixed test across the entire prescribed exponent range.
