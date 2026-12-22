Curated by Paata Ivanisvili

# SKETCH — packing-cantor-sums-2 (N191), constructor

Started 2026-12-21 22:24 PT. Main problem: N191 (only problem of this task).
Notation of `targets/packing-cantor-sums` (A, B, C): $s=d_a+d_b<1$, $\alpha=\log a/\log b\notin\mathbb Q$,
$\nu=\mu_a*\mu_b$, $E(r)=r^{-s}C_\nu(r)$, $\nu^\lambda=\mu_a*(\mu_b\circ S_\lambda^{-1})$, $K_\lambda=C_a+\lambda C_b$,
$\lambda_{jk}=b^k/a^j$ (orbit of the rotation by $\alpha$), heavy points $\omega_{u,v}$ (B Prop. 3.2).

## Ideas tried in the first hour (status)

### I1. Typical points + skew product + semicontinuity (goal 1, all irrational ratios)
Two-sided digit space, skew product $T(x,\omega)=(x+\alpha,\sigma\omega)$ over the rotation. Let $\Phi(x,\omega)$ be the
number of rectangles near the point at phase $x$ (counted over the infinite past). Then the actual multiplicity satisfies
$M_n\le\Phi(T^n(0,\omega))$, and for fixed $n$ the law of $\sigma^n\omega$ is the stationary law, so
$\eta(M_n\le L)\ge\psi_L(n\alpha)$ with $\psi_L(x)=\mathbb P(\Phi(x,\cdot)\le L)$. Since $\int\mathbb E\Phi<\infty$, $\psi_L\to1$
a.e. So by the tightness criterion (A Lemma 4.2) positivity for the fixed pair follows if
$\limsup_n\psi_L(n\alpha)>0$ for some $L$: a statement about ONE orbit of the rotation.
If $\psi_L$ were lower semicontinuous, minimality of the rotation would give the answer yes for every irrational ratio.
**Fails:** $\Phi(\cdot,\omega)$ is a countable sum of upper semicontinuous indicators; the relations of depth $\to\infty$
(heavy points) accumulate everywhere, so $\psi_L$ is not lower semicontinuous. For relations formed within the last $D$
levels semicontinuity holds; the failure is exactly the long-lived relations (lifetime $\ge D$), i.e. B's LL. Status: blocked at the
same place as B/C; the reduction itself is clean and new in this form.

### I2. Negative answer for a Liouville ratio (goal 2), rational imitation + corner pile-ups
Growth of multiplicity needs alive near-relations at EVERY scale. Rational imitation at $p_k/q_k$ gives factor
$\exp(\gamma_k\min(n,\log_{1/a}(q_kq_{k+1}/n)))$, $\gamma_k\approx2^{1-p_k-q_k}/q_k$; between $n\approx q_kq_{k+1}$ and
$n\approx q_{k+1}2^{p_{k+1}+q_{k+1}}$ no known mechanism forces growth. Corner arithmetic progressions (A Prop. 6.4) have the
same gap. Accounting: a relation with lifetime $L$ found by tuning $b$ costs $\approx L\log(1/a)$ nats of precision, and the next
one can then only be found at level $\gtrsim a^{-L}$; so tuned relations cannot cover all scales. Status: blocked;
strong heuristic evidence that no Liouville ratio is a counterexample.

### I3. Exact coincidences and a covering bound (goal 2 without Liouville)
Covering by DISTINCT copies: $P^s(C_a+C_b)\le C\,a^{ns}\cdot\#\{x_u+y_v:|u|=n,|v|=m(n)\}$ (uniform finiteness of
$P^s(K_\lambda)$, $\lambda\in[1,1/b]$). So $P^s=0$ if the exact multiplicity of a random level-$n$ rectangle tends to
infinity in probability along a subsequence. For an irrational ratio each digit relation is exact at most once (one position), and
by the S-unit theorem there are finitely many exact relations with a bounded number of nonzero digits. Status: open whether
some algebraic pair has enough exact relations; no example found.

### I4. Baire category
$b\mapsto r^{-s(b)}C_{\nu_b}(r)$ is upper semicontinuous and the localized transversality bound (C, Lemma C1-loc) holds on every
small interval for $r\le r_J$; hence the set of $b$ with $P^s(C_a+C_b)>0$ is comeager (and of full measure). So a
counterexample cannot come from a generic (dense $G_\delta$) Liouville argument as in Orponen's example. Status: provable, cheap.
