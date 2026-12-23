Curated by Paata Ivanisvili

# Hostile audit: metrics close to the round one on the sphere (N092, individual eigenfunctions)

- **Audited file:** `constructor_A.md`, md5 cb55cab0305840545ac8634b094e274d (statements: `blind_statements_A.md`, md5 8874dcb0e9b0b6bec55b9613664c3ae7). No other `blind_*` file was opened.
- **Time (PT):** 22 December 2026, start 04:17; short first version 04:34; final version: see the last line.
- **Code:** `code_audit_A/` (evidence and exact checks of identities; the verdict does not depend on it). Accepted text for the sheet: `code_audit_A/N092_text.tex`.
- "[P]" is the project's paper `paper/nodal-count-small-potentials/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 4 (criterion), (a) and (b) | **VALID** |
| Theorem 1 (almost every $\varepsilon$, portion $1-\delta$) | **VALID** |
| Theorem 2 (open set $\mathcal W$; (a) almost every $t$; (b) dense $G_\delta$, limsup) | **VALID** |
| Theorem 3 (degree four, positive portion) | **VALID** |
| Theorem 5 (most eigenfunctions live on one pair $\pm T$) | **VALID** |
| Corollaries 6, 7; Remarks 1, 2 | **VALID** |
| Quoted theorems (Facts K, S, R, F, W) | correct as used; one wrong theorem number (F1) |
| Novelty of Theorems 1–4, Corollaries 6, 7 | **NEW AS FAR AS I CAN TELL** |
| Novelty of the counting argument (Section 7) and of Theorem 5 | method **KNOWN**, statement **PARTLY KNOWN** (F2): J. Asch, A. Knauf 1999 |
| N092 | **reading (ii) is disproved** (individual eigenfunctions, generic metrics close to the round one); details in Section 8 |

I read every line and derived every step again. I found no gap; no argument has to be changed. The four fixes concern a citation, credits, one background sentence of the sheet and one word.

## 2. The quoted theorems against the originals (point 1 of the task)

**Fact K, S, R (Salamon 2004).** Read in the original. Theorem 2: $H\in C^\ell$, $\ell>2\tau+2+m$, $\tau>n-1$; hypothesis (3.6): $|H(x,0)-\int H(\xi,0)d\xi|+|H_y(x,0)-\omega|\varepsilon^{\tau+1}<M\varepsilon^\ell$. With $n=2$, $\tau=2$, $\ell=m+7$ the hypothesis of Fact K is stronger than (3.6). The constants depend on $n,\tau,c_0,m,\ell,M,\rho$ only, hence are uniform in $H$, in $\omega\in DC_\gamma$ and in the metric. (3.7) with $s=m+\frac12$ gives the factor $e^{1/2}$. The Hessian enters only through the inverse of its mean at $y=0$; so no analyticity and no largeness of $\ell$ beyond $m+7$ is needed. Fact S is Lemma 6 (loss of $\tau=2$ derivatives and a margin, $4\to1$). Fact R is Theorem 4 ($u\in C^{\ell+1}$, $v\in C^\ell$, $\ell>2\tau+2=6$; $C^8$ is enough).

**Fact F (Hitrik–Sjöstrand 2004).** The statement used is their **Theorem 2.4** (Section 2 of arXiv:math/0302297), not "Theorem 1.4"; the auxiliary propositions are 2.1–2.3 (fix F1). Their setting is connected domains (not necessarily simply connected), a canonical transformation with vanishing or non-vanishing actions, a Floquet factor $e^{i(S(\gamma)/h+k(\gamma)\pi/2)}$ and the improved Egorov property ($\tilde a_1=0$); analyticity is assumed "for simplicity". I derived the smooth version: over a disc a microlocally unitary operator with $\tilde a_1=0$ is unique up to a constant of modulus one and a factor $1+O(h)$ (their Proposition 2.1: the condition says that the argument of the symbol is constant); $U=V(V^*V)^{-1/2}$ makes it unitary to infinite order; the gluing constants form a cocycle with values in $U(1)$. Here $\Theta^*(\xi\,dx)=I\,d\phi$ exactly, so $S(\gamma)=0$ and only the Maslov integers stay. For a real symmetric differential operator $h^2\times$(second order) the Weyl symbol is even in $\xi$, so it has no term of order $h$.

**The two-scale problem does not occur in the quantum part.** $\varepsilon$ is fixed before $h\to0$. The maps $\Theta_{\varepsilon,i}$, hence the operators $U_{i,h}$ and $\nu_i$, do not depend on $t$, $r$, $k$, $h$; only the tori (as graphs $\alpha+\nabla S$ over $\mathbb T^2$) depend on $t,r$, and by (C6) they form a compact family in $C^\infty$. So all constants of Sections 5–8 may depend on $\varepsilon$ in an arbitrary way, and they are uniform in what tends to a limit.

**The two-scale problem of the classical part** is solved correctly by the $\mathsf m$-fold covering, $\mathsf m=\lceil1/\varepsilon\rceil$: the frequencies $(1+O(\varepsilon),O(\varepsilon))$ become $(1+o(1),-B_{0,i}'(J_2)+o(1))$; the remainder $\varepsilon^{N+1}\tilde r$ loses a factor $\mathsf m$ for each derivative in $x_1$ and is still $O(\mathsf m^{\ell+1}\varepsilon^{N+1})=O(\varepsilon)$ in $C^\ell$, since $N=\ell+1$.

**Fact W** is the Weyl law with Hörmander's remainder.

## 3. Classical part: Sections 3 and 4 (point 1)

- **3.0(a)–(d).** (a) $\Psi^*(dy\wedge dx)$ is invariant under an irrational translation, so constant, and exact, so zero. (b) Two tori with the same mean action are graphs of $J+\nabla S$, $J+\nabla S'$, meet at a critical point of $S-S'$, and are closures of the same orbit. (c), (d) are compactness arguments; $\gamma$ and the norms are closed conditions. Correct.
- **Lemma 3.1.** The loss of derivatives $30\to29\to26\to25\to20$ is right. $X_{G_2}(\omega\cdot\eta)=-\frac12\langle(\omega\cdot\partial Z)\eta,\eta\rangle$ (checked with a computer algebra system), so the quadratic part becomes constant. $\kappa_2$ is exact, homotopic to the identity, and fixes $\{\eta=0\}$.
- **Lemma 3.2.** The delicate points are: the mean of $w$ is $\Delta$ itself (part 4 of Lemma 3.1, periods of $y\,dx$); the bound $z\le C|\Delta|^3$; the use of 3.0(d) to know that $T'$ is near $T$. All are right. In (iii) the terms of $K_2(\theta,\Delta+w)$ that are not constant are $\langle A_T\Delta,w\rangle+\frac12\langle A_Tw,w\rangle+R_T$, and in both cases of the alternative ($z\le4C|\Delta|^3$ or $z\le(4C|\Delta|)^5$) the claim holds. In (iv) the cohomological equation is solved with the frequency $\omega(T')\in DC_\gamma$, not with $\omega(T)$; this is what makes the estimate quadratic. In case (i), (ii) with $H\ne H'$ only $z\le C(|\Delta|+\|G\|_4)$ is available, and only this is used.
- **Lemma 3.3.** Lower bound for the measure of the actions of the tori from an upper bound for the expansion of $J\mapsto\omega$ on the closed set $\mathcal C$ and from the injectivity of $\nabla H_0$. The grid argument is right for compact sets (the squares of size $s$ that meet $\mathcal C\cap U^\vartheta$ have total area tending to $|\mathcal C\cap U^\vartheta|$; the quadratic error is $O(s^3)$ per square). $C$ in the last display does not depend on $\vartheta,\varrho$, so $\gamma$, then $\vartheta$, then $\varrho$ can be chosen. For the count only $H\in C^\ell$ is used. The result holds for **every** $H\in\mathcal B_\varrho$, hence for every $g\in\mathcal W_\varepsilon$, not only for almost every parameter.
- **Lemma 4.1.** Signs checked: with $\{P,G\}=X_PG$ the time-one map of $\varepsilon^jX_G$ gives $-\varepsilon^jX_{|\xi|}G$, and the first mean is $-\bar f=-b$.
- **Lemma 4.2.** $|\Omega|=\sigma$, $\theta_1=(r+c)\,ds+dG$, $2\pi|\mathcal R_i|=\sigma(\mathcal A_i)$, $B_0'=\pm2\pi/\mathsf T$, and $B_0''\ne0$ is equivalent to $\mathsf T'\ne0$. By (H1) the annuli $\mathcal A_i,-\mathcal A_i$ are disjoint, so there are exactly two tori per level, and they are exchanged by time reversal.
- **Lemma 4.4.** The mean over the slow angle costs a division by $B'_\varepsilon$ and one power of $\varepsilon$; the remainder $\varepsilon^6F_\varepsilon\circ\Lambda_\varepsilon$ is $O(\varepsilon^6\mathsf m^4)\to0$ in $C^4$. Formula (4.2) checked symbolically.
- **(4.4), (4.5).** $\det D^2F(h)=-(1+h)B''$ with $F(z)=z+z^2/2$ (checked). The trick replaces isoenergetic KAM: tori of $F(\mathcal H)$ on $\{\mathcal H=e\}$ are tori of $\mathcal H$ with the frequency divided by $1+e$, and the dilation $\delta_s$ moves them to $\{\mathcal H=0\}$ without changing the frequency.
- **Lemma 4.5.** Deck transformations: $\Psi^{-1}\delta\Psi$ commutes with an irrational flow, so it is a translation, by $(2\pi/\mathsf m,0)$. So the torus and its conjugacy descend to the variables $\phi$.
- **Proposition 4.6.** (C1)–(C7) checked. The order of the choices ($\gamma$; constants of Section 3 and $\theta_3$; $\vartheta$; $\varepsilon_0$) is legitimate, because the constants do not get worse when $\vartheta,\varrho$ decrease. (C2): the curve $\{r(J)=r\}\cap U_i$ is a graph over a $J_1$-interval of length about $\frac12$; factor 8 is right. (C3): $q_i=B_{0,i}(r)+$ small, and the Lipschitz bounds from both sides come from Lemma 3.2(iv) for near tori and from the first statement for far ones; the uniform gap between different $i$ comes from the disjointness of the $\mathcal E_i$. (C5): the Jacobian of $\phi\mapsto x$ is $|\partial_\tau b|/|B'|$ (derived again); although $\partial_{\theta_2}$ of the conjugacy has size $\mathsf m\vartheta$ in the first component, its determinant is $1+O(\vartheta)$, so the density is $1+O(\vartheta)$. (C6): Fact R for one torus, then Fact K near it for all $j$, and uniqueness by Lemma 3.2(iii) and 3.0(b).

## 4. From quasimodes to eigenfunctions: Sections 5–7 (point 2)

- **Proposition 5.1.** $\nabla G=Y+h\nabla(\mathsf n\cdot u_r^{-1})$, $L_0=1$, $L_1=2\omega\cdot\mathsf n+\frac2i\omega\cdot\partial_\theta$ (the transport term uses $\operatorname{div}(\rho X)=0$); $\lambda_{01}=-2q$. The truncation $i+j\le5$ leaves $h(h+\varpi)^6$, $\varpi\le Ch^{9/10}$, that is $O(h^{32/5})$, better than the $O(h^4)$ that is needed. The pencil $\widehat P-\mu e^{2sf}$ is symmetric with a positive weight, so $\operatorname{Im}\mu=O(h^4)$. (Q2): $\partial_s\mathcal L=-q\mathcal L+O(|k|^{1/10})$. Correct.
- **Lemma 5.2(d)** (orthogonality of $u$ and $\bar u$) follows from the disjointness of $T$ and $-T$ (C7).
- **Proposition 6.1.** I derived (6.1)–(6.5) again. Near pairs ($|l-k|\le R^{1/5}$) are separated by the Diophantine condition: $cR^{-2/5}$ against errors $R^{-3/5}$ and a change $R^{-9/10}$ inside a cell. For far resonant pairs $\varrho\ge cR^{-4/5}$, so the difference of the speeds, $cR\varrho\ge cR^{1/5}$, dominates the error $R^{1/10}$ of (Q2). The number of cells and the number of partners are right, also for $i\ne i'$, where $\varrho=1$ by the last part of (C3). Exponents (recomputed in `identities.py`): $R^{-12/10}$ for each pair and each interval of length $R^{-9/10}$; total $R^{2+9/10-12/10}=R^{2-3/10}$; the bad sets of Corollary 6.2 have measure $O(R_n^{-1/5})$, summable for $R_n=(1+\beta)^n$.
- **At least two eigenvalues.** On the range of $1-\Pi$ the distance of the spectrum to $\mathcal L^2$ is $\ge cR^{-1}$, the error of the quasimode is $CR^{-2}$; so $\|(1-\Pi)u\|=O(R^{-1})$, and $\Pi u,\Pi\bar u$ are independent.
- **Counting.** $2R^2|\mathcal C_i|$ summed over $i$ is $(1-\eta-\eta_2-o(1))N_R$ by (C2), $dI=I_1dI_1dr$ and Weyl's law, and the intervals of isolated pairs are disjoint; so at most $(\eta+\eta_2+o(1))N_R$ of them contain a third eigenvalue. No information on the eigenfunctions outside the tori is needed. This is the principle of Asch and Knauf (F2), with two eigenvalues in each interval instead of one.
- **"Almost every parameter".** The exceptional null set comes from Borel–Cantelli over a countable sequence of energies and is a subset of one compact interval $\mathcal T_0$; countably many intervals cover $(0,\varepsilon_0)$. Correct.
- **Theorem 5.** With $\mathcal I'=\{1,\dots,L\}$, $\kappa=1-\eta$; the portion is $1-3\eta-\delta_1$; the mixed terms vanish by Lemma 5.2(c) and (C7).

## 5. From the two waves to the number of nodal domains: Section 8 (point 3)

- At a point $x\in\mathcal K$ the torus $T$ has two points over $x$, so the real function $\sqrt2\operatorname{Re}(e^{i\theta}u)$ is a sum of **two cosines** (four exponentials), with amplitudes $\sqrt{2d_1},\sqrt{2d_2}$.
- **Lemma 8.1.** With $a_1>a_2$ the function alternates on the lines $p=\pi l$ and is monotone in $p$ near its zeros, so the zero set is a union of graphs over $w$. The bounds $\rho+3$ and $R_1=(2\rho+\pi)/\mathsf s$ are right. The condition is stable in $C^1$. No small-ball estimate is needed.
- **Proposition 8.2, Lemma 8.3.** Two first order equations with errors $O(h)$ bound $e^{-iS/h}w_{j,n}$ in $H^1$; Rellich gives strong $L^2$ limits of the amplitudes, so the local form holds for all $x$ outside a set of small measure, in $C^1$ by elliptic regularity at scale $h$. The densities are those of $\mu_T$, so $|A_j|^2=d_j$.
- **Proposition 8.4 (bad region).** Localization with $\sum\chi_a^2=1$ gives for each nodal domain a disc of radius $2\mathsf rh$ in which it has area $\ge h^2/C$. This is a Faber–Krahn bound with the right local version, and it is what limits the number of nodal domains that are counted at a bad disc. The final count is $C(3\mathsf r+3)/(\mathsf rh)^2+C(\sigma(\mathbb S\setminus\mathcal K)+\epsilon)/h^2$. Correct, with an absolute constant $C_0$.
- **(H3) is decisive.** For quadratic $f$ (ellipsoids to first order) the two values of $|\partial_\tau\bar f|$ agree at every $x$ by symmetry, for functions of $x_3$ too; there the theorem says nothing, as it must, because for separable metrics the eigenfunctions in product form typically have a number of nodal domains of order $\lambda$. For $\cos2\phi$ the two values differ by $4\sin^2(2\phi_0)|x_1x_3|/|x_2|$ (checked numerically); so (H3) holds off $\{x_1x_2x_3=0\}$, and for $b_p$ on compact subsets, $p$ large.

## 6. Openness, Baire's theorem, and the examples (point 4)

- $\mathcal W_\varepsilon$ is a $C^{37}$-ball around $g_\varepsilon$ in the space of smooth metrics; the properties (C1)–(C7) hold for **every** $g\in\mathcal W_\varepsilon$; the measure-zero exception enters only through $t$. So $\mathcal W$ is open and (a) is right.
- 9.1(b): $\mathcal W^*$ is dense because almost every small $t$ is allowed. The proof that each $g_*\in\mathcal W^*$ is an interior point is by contradiction with a diagonal sequence $g^{(n)}\to g_*$; the continuity of finitely many eigenvalues and spectral projections is enough for each $n$, and (8.1) allows variable metrics. Then Baire's theorem for the open subset $\mathcal W$ of a Fréchet space. Correct. (b) gives limsup only, and the text says so.
- 9.2: the numbers 2.1, 8.1(b), 8.2, 8.3, 8.5, 8.6, (8.2) of [P] are right, and I derived Lemmas 8.2 and 8.6 again. (H2) for $b_p$: $\mathsf T$ is real analytic on $(0,1)$ and on $(-1,0)$ and tends to $\infty$ at $0$ (saddles at $\pm e_2$), so $\mathsf T'$ has finitely many zeros in the compact range. $\kappa-2\eta-\delta_1\ge1-\frac{3\delta}8-\frac\delta4$. Correct.
- 9.3: six nondegenerate critical points for small $|s|$, $\mathsf T\to\infty$ at the saddle level, null set $Z_s$. Correct.
- Corollary 6: for $\delta<a/2$ and $\operatorname{Area}(g)\ge2\pi$ the property $N(\varphi_j)/\lambda_j\to a\operatorname{Area}(g)/4\pi$ along a density-one sequence contradicts $\limsup\mathfrak p_\delta\ge1-\delta$. $g_\varepsilon\to g_0$ in $C^\infty$, so every $C^k$-neighbourhood of $g_0$ meets $\mathcal W$ in a non-empty open set. Correct. Corollary 7: Fubini; the Gaussian field has full support and nondegenerate finite marginals. Correct.

## 7. Attempts to break the claims, and numerical tests

1. *Metrics of revolution* ($f=f(x_3)$). (H1), (H2) can hold, (H3) never. Theorem 5 is then the elementary statement about $e^{\pm im\varphi}g(\theta)$, consistent.
2. *Exceptional eigenfunctions.* The text claims Theorem 5 for most eigenfunctions, not for all. This restriction is needed as far as the numerics show: in test 4 below a few eigenfunctions mix two pairs of tori.
3. *Other symmetric tori.* If $f$ has symmetries, $T$ and $-T$ are still the only tori on their level (H1), so no further multiplicity appears in the count "exactly two".
4. *Numerics without symmetry* (`asym_test.py`): $F=\varepsilon f+\varepsilon_1f_1$, $f=\frac83(x_3^4-x_1^4)$ ($\bar f=b_2$), $f_1$ a random combination of all harmonics of degree 1 to 5 with maximum 1, all eigenfunctions in a window, no parity classes.

| $n$ | $\varepsilon,\varepsilon_1$ | number | $D/(\lambda\,\mathrm{Area}/4\pi)$ mean, max | standard deviation of the quantized $b$: median, max |
|---|---|---|---|---|
| 40 | 0.04, 0.01 | 160 | 0.0167, 0.031 | 0.044, 0.057 |
| 64 | 0.05, 0.01 | 125 | 0.0092, 0.019 | 0.053, 0.165 |

   For random spherical harmonics the ratio is about $0.060$. So $D\approx0.6\sqrt\lambda$ here, smaller than in the constructor's test, whose metric is even in each coordinate. In the second case the width of the clusters is $3.2$, so they overlap. The value $0.165$ belongs to four eigenfunctions with $\sqrt\lambda=63.942$, which mix two pairs of tori: a resonance, as the theory allows for a small portion.
5. *Pairs and speeds* (`pairs_test.py`): for $n=40$, 118 of 124 eigenvalues form 59 pairs with a median splitting $5.5\cdot10^{-8}$ of $\sqrt\lambda$, against a median distance $1.1\cdot10^{-2}$ between pairs. Under $g\mapsto e^{2tf}g$, $t=10^{-3}$, $\sqrt\lambda$ moves by up to $4.2\cdot10^{-2}$, and the law $-t\sqrt\lambda\int f\,d\mu$ has a median error $4\cdot10^{-5}$.
6. *Identities and exponents* (`identities.py`): (4.2), (4.4), (C4), Lemma 3.1, (H3) for $\cos2\phi$, the exponents of Proposition 6.1.

## 8. Does this answer the source? (point 5)

I compared §6.5 of Nazarov–Sodin (arXiv:1003.4237, p. 30) word by word with the sheet; the quotation is exact, and "Theorem 5.7" is the theorem on Gaussian spherical harmonics. The source is vague ("randomly chosen high-energy Laplace eigenfunction", "tempting to expect"). The later texts of 2016 and 2020 speak of the individual eigenfunction, so reading (ii) is the main reading.

**Decision.** Reading (ii) as printed on the sheet (generic smooth $g$ that is $C^k$-close to $g_0$; $N(\varphi_j)=(a+o(1))\lambda_j$ along a density-one subsequence) is **disproved**: for every $k$ every $C^k$-neighbourhood of $g_0$ contains a non-empty open set of metrics in which it fails for all metrics of a dense $G_\delta$ subset, and, in the sense of measure, it fails with positive probability for natural Gaussian random metrics. With [P] the same is known for small potentials. I recommend `result: disproved`, `progress: full`, and the literature status unchanged (UNCLEAR). The sheet must say exactly what stays open:
- generic metrics outside $\mathcal W$ (is the count wrong for generic metrics in a full neighbourhood of $g_0$?), and all metrics of an open set;
- the version of 2020, "at least some portion of them": for the metrics of Theorem 1 this portion is at most $\delta$; whether it is positive is not decided;
- lower bounds, $\limsup N(\varphi_j)=\infty$ (Question 8 of Sodin's lectures);
- reading (i) as before (it is known for long windows and is not affected).

## 9. Literature and novelty (point 6)

About 35 searches on arXiv (nodal domains or components with generic metrics, perturbations, integrable and KAM systems; eigenfunctions and quasimodes on tori; semiclassical measures and KAM; the authors named in the task), Crossref and OpenAlex citation lists of Asch–Knauf, Thomas–Wassell, Gomes–Hassell and Gomes, general web searches, and two repositories of unrefereed manuscripts, all on 22 December 2026. Nothing on the number of nodal domains of eigenfunctions of generic metrics on the sphere.

**What is known and must be credited**
- **J. Asch, A. Knauf, *Quantum transport on KAM tori*, Comm. Math. Phys. 205 (1999), no. 1, 113–128, DOI 10.1007/s002200050670, arXiv:math-ph/9812006, Section 2 ("box counting principle") and Theorem 4.1.** For $-\frac{\hbar^2}2\Delta+V$ with a smooth periodic $V$ at high energies they separate KAM quasimodes by varying the quasimomentum $k$; the number of intervals with more than one eigenvalue is at most the number of eigenvalues that are left over by Weyl's law; so, on average over $k$, a proportion $1-O(E^{-1/2})$ of the eigenfunctions is within $2\hbar^N$ of single KAM quasimodes. This is the counting argument of Section 7 and the analogue of Theorem 5. New in the present text: metrics on the sphere (completely degenerate unperturbed flow), an open set of metrics, almost every parameter of a one-parameter family instead of the mean over $k$, the pairs $\pm T$.
- A. I. Shnirelman, *The asymptotic multiplicity of the spectrum of the Laplace operator*, Uspekhi Mat. Nauk 30 (1975), no. 4(184), 265–266 (details in his addendum to Lazutkin's book, pp. 313–337): because of the pairs $T,-T$ the spectrum of a nearly integrable geodesic flow in dimension two is asymptotically multiple.
- V. F. Lazutkin, *KAM Theory and Semiclassical Approximations to Eigenfunctions*, Springer, 1993, DOI 10.1007/978-3-642-76247-5: quasimodes attached to a KAM set. L. E. Thomas, S. R. Wassell, J. Math. Phys. 36 (1995), no. 10, 5480–5505, DOI 10.1063/1.531273: approximate eigenfunctions of $-\Delta+V$ on the two-sphere at high energy in nearly integrable regions.
- S. Gomes, A. Hassell (JEMS 24 (2022), 1769–1790; Theorem 1.1 of the arXiv version in the Gevrey case, Theorem 4.1 in the smooth case) and S. Gomes (Anal. PDE 16 (2023), 119–171) are cited correctly: positive mass on almost every torus, for almost every parameter; variation of a parameter as in A. Hassell (2010). H. Yuan, Y. Li (arXiv:2502.11445) extend this to weaker arithmetic conditions, again with positive mass.
- S. Zelditch's book (*Eigenfunctions of the Laplacian on a Riemannian manifold*, 2017) says that it has not been proved that a positive proportion of the eigenfunctions localizes on tori in the KAM situation; so the statement of Theorem 5 for metrics was not known to a specialist at that time.
- Two waves with different amplitudes: Kurlberg–Wigman (2018), cited correctly. S. Maji, M. Mukherjee, S. Saha (arXiv:2507.04928): fixed energies only. Ingremeau; Jung–Zelditch; Eswarathasan–Rivière; Chatterjee–Galkowski: no overlap.

**Verdicts.** Theorems 1–4, Corollaries 6, 7: new as far as I can tell. Theorem 5: the method is known, an analogue for periodic Schrödinger operators is known; new as far as I can tell for metrics on surfaces. Section 3: elementary, no novelty claimed (correct).

## 10. Required fixes

**F1 (citation; Fact F and `MAIN_READY.txt`).** Replace "Theorem 1.4 (existence of $U$ …" by "**Theorem 2.4** (existence of $U$ …" and "their Propositions 1.1–1.3" by "their Propositions **2.1–2.3**".

**F2 (credits).**
- Section 7, before Proposition 7.1, add: "The following counting argument is due to J. Asch and A. Knauf (Comm. Math. Phys. 205 (1999), 113–128, Section 2 and Theorem 4.1), who used it for periodic Schrödinger operators at high energies. That a torus and its time reversal make the spectrum asymptotically multiple is due to A. I. Shnirelman (1975)."
- Section 11, "Known before": add the four references of Section 9 above (Asch–Knauf, Shnirelman, Lazutkin's book, Thomas–Wassell).
- Section 11, "New as far as we can tell", replace (1) and (2) by: "(1) Theorems 1–4 and Corollaries 6, 7. (2) Theorem 5 for metrics on $\mathbb S^2$: for almost every parameter all but a portion $O(\eta)$ of the eigenfunctions live each on *one* pair $\pm T$ of tori (full mass). The counting argument is that of Asch and Knauf, who proved an analogous statement, on average over the quasimomentum, for periodic Schrödinger operators at high energies."
- Section 13, "Credit": replaced by the text in `N092_text.tex`.

**F3 (background on the sheet).** The sheet cites Conjecture 42 of Eswarathasan–Kolokolnikov (ellipsoids close to the sphere) as open. An unrefereed manuscript of Z. He (1 December 2026, <https://worldresearchstate.com/research/papers/WRS-P001418/v/1/>) proves the list for three different axes and shows that the lists for the oblate and the prolate case have to be exchanged (fixed degree, small deformation). Mention it; its proof was not checked here.

**F4 (wording).** Status line, "(1) an explicit one-parameter family": $f$ depends on a number $p=p(\delta)$ that is not computed. Say "a one-parameter family", and on the sheet "an even polynomial $f$".

No other change is needed. Statements elsewhere that become outdated: `paper/nodal-count-small-potentials/main.tex`, line 119 (item "Metrics") and Remark 9.5 (line 688: "We do not know whether the results have an analogue for metrics close to the round one", and the sentence on resonances).

## 11. Accepted wording for the sheet

The complete text (head, restatement, previous results, progress, open points, references) is in `code_audit_A/N092_text.tex`; it was compiled in a copy of the sheet. Main statements:

> **Theorem.** For every $\delta\in(0,1)$ there are an even polynomial $f$ on $\mathbb R^3$, a number $\varepsilon_0>0$ and an open set $\mathcal W$ of smooth metrics on $\mathbb S^2$ that contains $g_\varepsilon=e^{2\varepsilon f}g_0$ for $0<\varepsilon<\varepsilon_0$ (so $g_0$ lies in the closure of $\mathcal W$) such that (a) $\liminf_{X\to\infty}\mathfrak p_\delta(g_\varepsilon;X)\ge1-\delta$ for almost every $\varepsilon\in(0,\varepsilon_0)$, and for every $g\in\mathcal W$ the same holds for $e^{2tf}g$ for almost every sufficiently small $|t|$; (b) $\limsup_{X\to\infty}\mathfrak p_\delta(g;X)\ge1-\delta$ for all $g$ in a dense $G_\delta$ subset of $\mathcal W$.
>
> **Corollary.** Let $\delta<a/2$ and let $\mathcal W$ be so small that all its elements have area at least $2\pi$. Then reading (ii) is false for $g_\varepsilon$ for almost every $\varepsilon\in(0,\varepsilon_0)$ and for all $g$ in a dense $G_\delta$ subset of $\mathcal W$. In particular $g_0$ has no neighbourhood $\mathcal U$ such that reading (ii) holds for all $g$ in a residual subset of $\mathcal U$.

Not acceptable: "for all metrics in an open set"; "for generic metrics close to the round one the count is $o(\lambda)$" without the restriction to $\mathcal W$; "the counting argument is new"; "explicit".

*Final version, 22 December 2026, 04:53 PT.*
