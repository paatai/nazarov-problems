Curated by Paata Ivanisvili

**STATUS: PROVED** (constructor's claim; audit pending). For the trigonometric ensemble $f_L$ on $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$, with the
cube or the ball cutoff and any $m\ge2$, Theorem A (§1.4) gives $\mathbb P\{N(f_L)<(\nu_\Lambda-\varepsilon)V_L\}\le Ce^{-cL^m}$ for all $L\ge1$, with
$c,C$ depending only on $m$, the cutoff and $\varepsilon$. The case $m=2$ was completed first (stage 1), with the dimension-dependent tools taken
from the verified planar paper `paper/nodal-concentration-bf/main.tex`. All $m\ge3$ (stage 2) uses the verified tools of
`targets/kostlan-lower-tail/constructor_A.md` §§8–9, whose hypotheses are checked at the end of §8. Theorem B (§9) shows the speed is optimal for every
$m\ge2$: $\mathbb P\{N(f_L)\le\varepsilon'V_L\}\ge e^{-C'L^m}$ for every $\varepsilon'>0$. This confirms the planner's Cameron–Martin shift, once a Kac–Rice
bound for the number of components of $\{f_L=-t\}$ is added. The proof follows `targets/EIGHTH_PASS_CANDIDATES.md` §2: a smooth spectral split
(Lemma S); a periodization identity that turns the smooth part into white noise convolved with a fixed Schwartz kernel on $\mathbb R^m/2\pi L\mathbb Z^m$
(Lemma P); the planar lower-tail machinery for that field; a Plancherel–Pólya bound (Lemma PP) plus one chi-square deviation for the boundary
shell; and means bounded uniformly in $L$ by coupling $f_L(\cdot/L)$ with the limit field (Proposition T). $\nu_\Lambda>0$ is NS16 Theorem 1 with
Appendix C.2. $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$ is NS16 Theorem 3: for the cube via NS16 §2.1, for the ball via Lemma 1.1 here. Literature
verdict (§11): NEW AS FAR AS WE CAN TELL.

**Claim ledger.** P = `paper/nodal-concentration-bf/main.tex` (verified planar paper); K = `targets/kostlan-lower-tail/constructor_A.md`
(verified, `targets/kostlan-lower-tail/AUDIT.md`: tools 9.1–9.6 and Lemma 8.4 VALID); NBF = `targets/nodal-concentration-bf/constructor_A.md`.

| Claim | Statement (short) | Tag | Pointer / depends on |
|---|---|---|---|
| Thm A, $m=2$ | lower tail at speed $L^m$, both cutoffs, all $L\ge1$ | [proved] | §8; Lemmas S, P, V, PP, X, G, C, M, U, Prop. T; T1–T7 with the P versions |
| Thm A, $m\ge3$ | same | [proved] | §8 with the K versions of T1–T4, T6 (K 9.1–9.3, 9.5, 8.4); hypotheses checked at the end of §8 |
| Thm B | $\mathbb P\{N(f_L)\le\varepsilon'V_L\}\ge e^{-C'L^m}$, all $m\ge2$, all $L\ge1$ | [proved] | §9: Lemmas R, Mo, KR, CM |
| F1 | $\nu_\Lambda>0$ | [proved] (citation) | NS16 Thm 1 + App. C.2 (§1.3) |
| F2 | a.s. $F_\Lambda$ has no singular zero | [proved] (citation) | NS16 Lemma 6 (§1.3) |
| F3 | $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$ | [proved] (citation + check) | NS16 Thm 3; cube: NS16 §2.1; ball: Lemma 1.1 |
| 1.1 | both ensembles are tame; scaled kernels converge with all derivatives | [proved] | §1.3 |
| T1–T7 | stability, counting facts, chart invariance, Morrey, Hoeffding, few bad cells, smooth versions | [proved; transplanted] | P Lemmas 2.1, 2.3, 2.5, 3.1, 4.1, Cor. 3.2; K 8.4, 9.1–9.5 |
| S | smooth spectral split $f_L=f_\chi+r$, $\mathbb E\lVert r\rVert_2^2\le2m\eta$ | [proved; new] | §3 |
| P | periodization identity $f_\chi(\cdot/L)\overset d=c_L\,q^{\rm per}*W_L$ | [proved; new] | §4 |
| V | smooth versions, finite range, stationarity of $F_r,G_r$ on $\mathbb T_L$ | [proved] | T7 |
| PP | $\sum_{U}\sup_U\lvert\phi(\cdot/L)\rvert^2\le4^mV_L\lVert\phi\rVert_2^2$ over disjoint unit cubes | [proved; new in this form] | §5 |
| X | $\mathbb P\{\lVert r\rVert_2^2\ge\tau\}\le e^{-D\tau/8}$ if $\mathbb E\lVert r\rVert_2^2\le\tau/4$ | [proved] | §5 |
| G | remainder $G_r$: variances $\to0$ and row sums bounded, uniformly in $L$ | [proved; new] | §6 |
| C | coupling $f_L(\cdot/L)\to F_\Lambda$ in $C^2_{loc}$ in probability | [proved; new] | §7 |
| M, U | liminf of tile-count means; uniform smallness of near-critical points | [proved] | §7; NS16 Thm 1, Lemma 6 |
| T | means of truncated tile counts $\ge(\nu_\Lambda-3\eta')s^m$, uniformly in $L$ | [proved; new] | §7 |
| R | a.s. $f_L$ is Morse, $0$ and $-t$ are regular values; $N$ is locally constant on regular functions | [proved] | §9; transversality, Ehresmann |
| Mo | components of a regular level $\le$ critical points below it | [proved] | §9; Morse theory, Lefschetz duality |
| KR | $\mathbb E\#\{\nabla f_L=0,\,f_L<-t\}\le C_{KR}e^{-t^2/4}L^m$ | [proved] | §9; area formula, Fatou |
| CM | $\mathbb P(A)\ge\mathbb P(A-h)^2e^{-\lvert h\rvert^2}$ | [proved] | §9 |
| Num | $m=2$: Lemma PP ratio $\approx0.11\le1$; $N/V_L\approx0.0042$ (cube), $0.0030$ (ball), sd$\cdot\sqrt{V_L}$ flat in $L$ | [numerical] | `code_A/numerics_m2.py`, `code_A/output_m2.txt` (evidence only) |
| Lit | Theorem A not in the literature; Theorem B elementary | literature check | §11 |

External inputs used as black boxes: NS16 Theorems 1 and 3, Lemma 6, Appendix C.2 (and §§1.4.1, 1.5.2, 2.1); Borell–TIS; Hoeffding's lemma;
Kolmogorov–Chentsov; Gilbarg–Trudinger Lemma 7.16 (inside T4); Poisson summation; the area formula; the transversality theorem; Ehresmann's
fibration theorem; Milnor's CW structure of sublevel sets; Lefschetz duality.

Timestamps (from `TZ=America/Los_Angeles date`, Mon Dec 21 2026): readings and literature searches completed before 06:03 AM PST; stage 1
($m=2$) written 06:03–06:14 AM PST; stage 2 (all $m\ge3$) from 06:14 AM PST.

# trig-lower-tail (N095, proposed item (11)) — Constructor A

Tags as in `targets/ROLES.md`: [proved] (full proof written here; audit pending), [conditional on X], [numerical] (evidence only), [failed].
No constant chasing: constants are named but not optimized.

**Overview.** The route is the one planned in `targets/EIGHTH_PASS_CANDIDATES.md` §2:
1. a smooth spectral split $f_L=f_\chi+r$ (Lemma S, §3);
2. the exact identity $f_\chi(\cdot/L)\overset d=c_L\,(q^{\rm per}*W)$ on the torus $\mathbb T_L=\mathbb R^m/2\pi L\mathbb Z^m$ (Lemma P, §4);
3. the planar lower-tail machinery applied to $q^{\rm per}*W$ (§8): finite-range truncation, flow-box stability, Hoeffding over colour classes, and
   a Borell–TIS bound for the number of bad tiles, whose variance proxy is uniform in $L$ (Lemma G, §6);
4. a Plancherel–Pólya bound (Lemma PP, §5) that controls the boundary-shell remainder $r$ on all but a small fraction of the tiles, at the cost of
   one chi-square deviation (Lemma X);
5. lower bounds, uniform in $L$, for the means of the truncated tile counts, by coupling $f_L(\cdot/L)$ with the limit field $F_\Lambda$
   (Lemma C and Proposition T, §7).

Theorem B (§9) uses Cameron–Martin, Morse theory and a Kac–Rice upper bound. Risks are discussed in §10, the literature in §11, and the proposed
sheet text is in §12.

## 1. Setting, normalizations, statements

### 1.1 The ensemble
Fix $m\ge2$ and $B\in\{[-1,1]^m,\ \bar B(0,1)\}$ (cube or closed unit ball); all constants may depend on $m$ and $B$. $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$
carries the normalized measure, $\lVert\phi\rVert_2^2=(2\pi)^{-m}\int_{\mathbb T^m}\phi^2$. For real $L\ge1$ let $\Lambda_L=\mathbb Z^m\cap LB$ (for the cube this is
$\{|k|_\infty\le\lfloor L\rfloor\}$), $D=\#\Lambda_L$, and let $\Lambda_L^+$ contain exactly one of $k,-k$ for each $k\in\Lambda_L\setminus\{0\}$. With i.i.d. $N(0,1)$
coefficients,
$$f_L(x)=D^{-1/2}\Bigl(\xi_0+\sum_{k\in\Lambda_L^+}\sqrt2(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)\Bigr),\qquad \mathbb Ef_L(x)f_L(y)=K_L(x-y),\quad
K_L(x)=\frac1D\sum_{k\in\Lambda_L}e^{ik\cdot x}.$$
$N(f)$ is the number of connected components of $Z(f)=f^{-1}(0)\subset\mathbb T^m$, and $V_L=(2\pi L)^m$. $H_L$ denotes the $D$-dimensional space of real
trigonometric polynomials with frequencies in $\Lambda_L$. The coefficient vector is standard Gaussian in $\mathbb R^D$, and the coefficient map
$\mathbb R^D\to H_L$ is a linear isomorphism, so the law of $f_L$ on $H_L$ has a positive density.

**Lattice facts.** (E1) $(L/\sqrt m)^m\le D\le(3L)^m$ for $L\ge1$. Indeed, $\{|k|_\infty\le L/\sqrt m\}\subset\Lambda_L\subset\{|k|_\infty\le L\}$, and
$x\le2\lfloor x\rfloor+1\le3x$ for $x\ge1$, while $2\lfloor x\rfloor+1\ge1\ge x$ for $x<1$.

(E2) For a convex body $K$ with $\bar B(0,1)\subset K$ and $t>\sqrt m/2$:
$$(t-\tfrac{\sqrt m}2)^m|K|\le\#(\mathbb Z^m\cap tK)\le(t+\tfrac{\sqrt m}2)^m|K|.$$
The unit cubes centred at the points of $\mathbb Z^m\cap tK$ have disjoint interiors and lie in $tK+\bar B(0,\frac{\sqrt m}2)\subset(t+\frac{\sqrt m}2)K$.
They cover $(t-\frac{\sqrt m}2)K$, because the centre $k$ of a cube containing $z\in(t-\frac{\sqrt m}2)K$ lies in $z+\bar B(0,\frac{\sqrt m}2)\subset tK$.
Hence, applying this to $K=B$ with $t=L$ and $t=(1-\eta)L$: $D/L^m\to|B|$, and $D^{-1}\#(\Lambda_L\setminus(1-\eta)LB)\to1-(1-\eta)^m\le m\eta$ for
$\eta\in(0,1)$. The same cube argument shows that $L^{-m}\sum_{k\in\Lambda_L}g(k/L)\to\int_Bg$ for every $g\in C(\mathbb R^m)$ (Riemann sums).

(E3) $\Lambda_L$ is invariant under permutations and sign changes of the coordinates and contains $0,\pm e_1,\dots,\pm e_m$. Hence
$$D^{-1}\textstyle\sum_{k\in\Lambda_L}kk^{\mathsf T}=L^2\sigma_L^2I,\qquad\sigma_L^2=D^{-1}\sum_{k\in\Lambda_L}k_1^2/L^2 .$$
Moreover $\sigma_-^2:=\inf_{L\ge1}\sigma_L^2>0$. For $L\to\infty$, $\sigma_L^2\to\sigma_B^2:=|B|^{-1}\int_B\lambda_1^2\,d\lambda>0$ by (E2); and for $1\le L\le L'$,
$\sigma_L^2\ge2/((3L')^mL'^2)$, since $\pm e_1\in\Lambda_L$ and $D\le(3L)^m$.

### 1.2 The limit field and $\nu_\Lambda$
Let $k_\Lambda(w)=|B|^{-1}\int_Be^{i\lambda\cdot w}d\lambda$ (real, even, entire), and let $F_\Lambda$ be the centred stationary Gaussian field on $\mathbb R^m$ with
covariance $k_\Lambda$ (a $C^\infty$ version is constructed in Lemma C). In the notation of NS16 §1.1, where $k=\mathcal F\rho=\int e^{2\pi i\lambda\cdot x}d\rho(\lambda)$,
the spectral measure of $F_\Lambda$ is $\rho_\Lambda$, the uniform probability measure on $(2\pi)^{-1}B$. **$\nu_\Lambda$ is the constant $\nu$ of NS16
Theorem 1 for $\rho_\Lambda$**: $N(F_\Lambda;S(R))/\operatorname{vol}S(R)\to\nu_\Lambda$ a.s. and in $L^1$ for every bounded open convex $S\ni0$. Here
$N(u;U)$ is the number of components of $Z(u)$ contained in $U$.

Normalization check. NS16 §2.1 works on $\mathbb R^m/\mathbb Z^m$ with frequencies $e^{2\pi i\nu\cdot x}$, $|\nu|_\infty\le n$, and its limiting spectral
measure is the normalized Lebesgue measure on $[-1,1]^m$. Its field is $G(w)=F_\square(2\pi w)$ in law, so $\nu(G)=(2\pi)^m\nu_\square$. Up to a
constant factor, which does not change zero sets, NS16's degree-$n$ polynomial with $n=\lfloor L\rfloor$, composed with $x\mapsto x/2\pi$, has the
covariance of our cube $f_L$. So NS16's asymptotics $\mathbb EN\sim\nu(G)n^m$ reads $\mathbb EN(f_L)\sim\nu_\square(2\pi L)^m=\nu_\square V_L$, as in the task.

### 1.3 Where $\nu_\Lambda>0$ and the mean asymptotics are proved
**(F1) $\nu_\Lambda>0$.** NS16, Theorem 1 (`thm:Euclid-version`, §1.1) gives $\nu>0$ under ($\rho1$)–($\rho4$). Here:
- ($\rho1$) $\int|\lambda|^4d\rho<\infty$ holds because $\rho_\Lambda$ has compact support;
- ($\rho2$) (no atoms) holds because $\rho_\Lambda$ is absolutely continuous;
- ($\rho3$) holds because the support has interior points, so it lies in no hyperplane;
- ($\rho4$) holds by NS16, Appendix C.2 (Majer's interior point criterion: "In particular, condition ($\rho4$) is satisfied when $0\in\operatorname{spt}(\rho)$").
  Here $0\in\operatorname{spt}\rho_\Lambda$, and $0$ is interior to its convex hull. Alternatively, Appendix C.1 (the quadratic hypersurface criterion)
  applies, since a set with interior points lies on no quadric.

**(F2) No singular zeros of $F_\Lambda$.** $F_\Lambda$ is normalized ($k_\Lambda(0)=1$), $k_\Lambda$ is $C^\infty$ with bounded derivatives, and
$\operatorname{Cov}\nabla F_\Lambda(0)=|B|^{-1}\int_B\lambda\lambda^{\mathsf T}d\lambda=\sigma_B^2I$. So the standing assumptions (i), (ii) of NS16 §5.1 hold on every ball,
and NS16 Lemma 6 (`lemma:Bulinskaya`, §5.3) gives: almost surely there is no $y\in\mathbb R^m$ with $F_\Lambda(y)=0=\nabla F_\Lambda(y)$ (take $R\in\mathbb N$,
$R\to\infty$). As in P Lemma 2.2(b), for every compact $Q$ the events $\{\mathrm{Crit}_\mu(F_\Lambda;Q)\neq\varnothing\}$ decrease as $\mu\downarrow0$ to a null
event, so their probabilities tend to $0$. Here $\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$.

**(F3) $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$.** This is NS16 Theorem 3 (`thm:manifold`) with $\phi\equiv1$ (§1.5.2), for the tame parametric
Gaussian ensemble $(f_L)$ on the compact manifold $\mathbb T^m$. For the cube, tameness is checked in NS16 §2.1; for both cutoffs it is checked in
Lemma 1.1. Theorem 3 is stated for countable index sets; we apply it along an arbitrary sequence $L_j\to\infty$.

**Lemma 1.1 (tameness, both cutoffs) [proved].** For every $R$ and all multi-indices $\alpha,\beta$,
$\partial_u^\alpha\partial_v^\beta K_L((u-v)/L)\to\partial_u^\alpha\partial_v^\beta k_\Lambda(u-v)$ uniformly for $|u|,|v|\le R$. Consequently $(f_L)$ is a tame ensemble
on $\mathbb T^m$ (NS16 Definitions 5, 6) whose local limit at every point has spectral measure $\rho_\Lambda$, and $\mathbb E|N(f_L)/L^m-(2\pi)^m\nu_\Lambda|\to0$.

*Proof.* With $w=u-v$ and $h_w(\lambda)=i^{|\alpha|}(-i)^{|\beta|}\lambda^{\alpha+\beta}e^{i\lambda\cdot w}$,
$$\partial_u^\alpha\partial_v^\beta K_L(w/L)=\frac{L^m}D\cdot L^{-m}\sum_{k\in\Lambda_L}h_w(k/L).$$
Let $C_k=k/L+L^{-1}[-\frac12,\frac12)^m$ and $B_L=\bigcup_{k\in\Lambda_L}C_k$. Then
$$\Bigl|L^{-m}\sum_kh_w(k/L)-\int_Bh_w\Bigr|\le|B_L|\cdot\mathrm{Lip}(h_w)\frac{\sqrt m}{2L}+\sup|h_w|\cdot|B_L\triangle B| ,$$
with $\mathrm{Lip}$ and $\sup$ taken over $B+\bar B(0,\sqrt m)$, where $\mathrm{Lip}(h_w)\le C_{\alpha\beta}(1+R)$. Moreover
$B_L\triangle B\subset\{\lambda:\operatorname{dist}(\lambda,\partial B)\le\sqrt m/(2L)\}$, whose measure tends to $0$, and $L^m/D\to|B|^{-1}$ (E2). This proves the
convergence, with limit $|B|^{-1}\int_Bh_w=\partial_u^\alpha\partial_v^\beta k_\Lambda(u-v)$.

Tameness in the charts $\pi_a(u)=a+u$, $u\in(-\pi,\pi)^m$, $a\in\mathbb T^m$:
- (i) Controllability: for all multi-indices,
  $|L^{-|\alpha|-|\beta|}\partial_x^\alpha\partial_y^\beta K_L(x-y)|\le D^{-1}\sum_k|k^{\alpha+\beta}|L^{-|\alpha|-|\beta|}\le1$, so $\lVert K_L\rVert_{L,Q,2}\le1$ for every $Q$. The
  matrix $C_{x,L}$ of NS16 Definition 3 equals $\sigma_L^2I$ with $\sigma_L\ge\sigma_->0$ (E3).
- (ii) The scaled kernels have the translation-invariant limit $k_\Lambda$.
- (iii) $\rho_\Lambda$ has no atoms.

The transition maps of the atlas $\{\pi_a\}$ are translations, so it has uniformly bounded distortions; the ensemble is invariant under the transitive
group of translations. By the two observations of NS16 §1.4.1, checking (i)–(iii) at one point of one chart suffices. Theorem 3(iii) with
$\operatorname{vol}_X=$ Lebesgue measure gives $n_\infty=\nu_\Lambda\cdot\mathrm{Leb}$, so $n_\infty(\mathbb T^m)=(2\pi)^m\nu_\Lambda$. Theorem 3(i) with $\phi\equiv1$
gives the last claim; $N(f_L)$ is a random variable by Lemma R(c), so $\mathcal E^*=\mathbb E$. $\square$

### 1.4 Statements
**Theorem A.** For every $\varepsilon>0$ there are $c,C>0$ depending only on $m$, $B$, $\varepsilon$ with
$$\mathbb P\{N(f_L)<(\nu_\Lambda-\varepsilon)V_L\}\le Ce^{-cL^m}\qquad(L\ge1).$$

**Theorem B.** For every $\varepsilon'>0$ there is $C'$ depending only on $m$, $B$, $\varepsilon'$ with $\mathbb P\{N(f_L)\le\varepsilon'V_L\}\ge e^{-C'L^m}$ for
all $L\ge1$. In particular, for $0<\varepsilon<\nu_\Lambda$, taking $\varepsilon'=(\nu_\Lambda-\varepsilon)/2$ gives
$\mathbb P\{N(f_L)<(\nu_\Lambda-\varepsilon)V_L\}\ge e^{-C'L^m}$. So the speed $L^m$ (equivalently $D$) in Theorem A is optimal.

## 2. Tools from verified repository files

Notation: $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$, $\Lambda^\circ(x,t)$ its interior, $\pi_L:\mathbb R^m\to\mathbb T_L=\mathbb R^m/2\pi L\mathbb Z^m$, $N(u;U)$ and
$\mathrm{Crit}_\mu$ as above, and $N_{\mathbb T_L}(g;O)$ the number of components of $Z(g)\subset\mathbb T_L$ contained in an open $O\subset\mathbb T_L$.

**T1 (stability; flow box).** $m=2$: P Lemma 3.1 (`lem:stab`) = NBF Lemma 2. $m\ge3$: K 9.1. Let $u\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$,
$\mu,\lambda>0$, $\ell=\mu/\lambda$, let $\Gamma$ be a compact component of $Z(u)$ and $W_\Gamma=\{x:\operatorname{dist}(x,\Gamma)<\ell\}$. Assume:
- (a) every $x\in W_\Gamma$ has $|u(x)|>\mu$ or $|\nabla u(x)|>\lambda$;
- (b) $\sup_{W_\Gamma}|g|<\mu$.

Then $Z(u+g)$ has a component $C_\Gamma\subset W_\Gamma$, and $\Gamma\mapsto C_\Gamma$ is injective on the compact components satisfying (a). Only the
sup norm of $g$ enters.

**T2 (counting facts).** $m=2$: P Corollary 3.2 (`cor:count`). $m\ge3$: K 9.2. For a bounded open $U\subset\mathbb R^m$:
- (a) locality: $N(u;U)$ depends only on $u|_{\bar U}$; the proof is purely topological;
- (b) superadditivity over disjoint open subsets; this is set-theoretic and holds verbatim for open subsets of $\mathbb T_L$;
- (c) lower semicontinuity: if $u\in C^2$ and $|u|+|\nabla u|>0$ on $\bar U$, then $N(u;U)<\infty$ and $N(v;U)\ge N(u;U)$ whenever
  $\sup_{\bar U}|v-u|<\tau(u,U)$;
- (d) measurability of $N(\Phi;U)$ for $C^2$ fields with a.s. $|\Phi|+|\nabla\Phi|>0$ on $\bar U$, and of truncated counts multiplied by the indicator
  of $\{\mathrm{Crit}_\mu=\varnothing\}$.

**T3 (chart invariance on $\mathbb T_L$).** K Lemma 8.4, whose proof is purely topological (it uses T2(a) and that the chart is a homeomorphism onto
an open set), with $\mathbb S^m$ replaced by $\mathbb T_L$. Let $Q$ be a closed cube of side $<2\pi L$. Then $\pi_L$ maps $Q$ homeomorphically onto a
compact set and $\operatorname{int}Q$ onto an open set, and for $g\in C(\mathbb T_L)$:
$$N(g\circ\pi_L;\operatorname{int}Q)=N_{\mathbb T_L}(g;\pi_L(\operatorname{int}Q)).$$

**T4 (Morrey, $p=2m$).** $m=2$: P Lemma 2.3 ($p=4$). $m\ge3$: K 9.3. For closed unit cubes $U$ and $\phi\in C^1$:
$$\sup_U|\phi|^p\le C_{M,m}\int_U\Bigl(|\phi|^p+\sum_i|\partial_i\phi|^p\Bigr).$$

**T5 (Hoeffding over colour classes).** P Lemma 2.5 (`lem:hoeffding`), dimension-free; K 9.4. If $X_j\in[0,M]$ have a common mean $m_X$,
$J=\bigsqcup_{b=1}^PJ_b$, and $(X_j)_{j\in J_b}$ are independent for each $b$, then
$$\mathbb P\Bigl\{\sum_JX_j\le|J|(m_X-t)\Bigr\}\le e^{-2t^2|J|/(PM^2)} .$$

**T6 (few bad cells, Borell–TIS).** $m=2$: P Lemma 4.1 (`lem:fewbad`), applied to the $2\pi L$-periodic lift, which is a centred stationary Gaussian
field on $\mathbb R^2$ with continuous paths, and to the squares $Q_j=\Lambda(sj,s)$. All $m$: K 9.5 on the compact metric space $\mathbb T_L$ (no
stationarity needed). Let $m_H^2=\max_j\mathbb E\sup_{E_j}H^2$ and $\sigma_H^2=\max_j\sum_k\sup_{x\in E_j,y\in E_k}|K_H(x,y)|$. If $\mu\sqrt\delta\ge2m_H$, then
$$\mathbb P\{\#\{j:\sup_{E_j}|H|\ge\mu\}\ge\delta|J|\}\le\exp\bigl(-\mu^2\delta|J|/(8\sigma_H^2)\bigr).$$

**T7 (smooth versions; the proof of P Lemma 2.1).** Let $W_E$ be white noise on a $\sigma$-finite measure space $(E,\vartheta)$, and let $y\mapsto h_y$
be a $C^{j+1}$ map from $\mathbb R^m$ (or $\mathbb T_L$) to $L^2(\vartheta)$ whose derivatives are bounded on compact sets. Then $Z(y)=W_E(h_y)$ has a version
with $C^j$ paths and $\partial^\alpha Z=W_E(\partial^\alpha_yh_y)$ a.s., $|\alpha|\le j$. If $h_y=0$ a.e. outside $V_y$, then $Z(y)$ is $\mathcal F(V_y)$-measurable.
Here $\mathcal F(V)$, the $\sigma$-algebra of the noise in $V$, gives independent $\sigma$-algebras for disjoint sets. The proof of P Lemma 2.1 uses
only three facts, all valid verbatim here:
- the increment bound $\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^2=\lVert\partial^\alpha h_x-\partial^\alpha h_y\rVert^2\le|x-y|^2\sup\lVert\nabla\partial^\alpha h\rVert^2$ (sup over a
  neighbourhood of the segment), with Kolmogorov–Chentsov;
- $L^2$-valued Riemann sums;
- the isometry.

In dimension $m$, Kolmogorov–Chentsov needs a moment of order $>m$ of the increments. Since they are Gaussian,
$\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^{2m}\le(2m-1)!!\,|x-y|^{2m}\sup\lVert\nabla\partial^\alpha h\rVert^{2m}$, and $2m>m$; for $m=2$ this is P's fourth moment.
For $C^j$ the argument is run for all $|\alpha|\le j$.

## 3. The smooth spectral split

**Lemma S [proved; new].** Let $\eta\in(0,\frac12]$, let $\varphi\ge0$ be an even $C^\infty$ mollifier with $\int\varphi=1$ and $\operatorname{supp}\varphi\subset\bar B(0,1)$,
let $\varphi_a=a^{-m}\varphi(\cdot/a)$, and put $\chi=\chi_\eta=\mathbf 1_{(1-\eta/2)B}*\varphi_{\eta/8}$.
- (a) $\chi\in C_c^\infty$ is even, $0\le\chi\le1$, $\chi=1$ on $(1-\eta)B$, and $\operatorname{supp}\chi\subset(1-\frac{3\eta}8)B$.
- (b) Let $(\xi_0',\xi_k',\eta_k',\xi_k'',\eta_k'')_{k\in\Lambda_L^+}$ be i.i.d. $N(0,1)$, $a_k=\chi(k/L)$, $b_k=(1-a_k^2)^{1/2}$, and
  $$f_\chi=D^{-1/2}\Bigl(\xi_0'+\sum_{\Lambda_L^+}a_k\sqrt2(\xi_k'\cos k\cdot x+\eta_k'\sin k\cdot x)\Bigr),\qquad
  r=D^{-1/2}\sum_{\Lambda_L^+}b_k\sqrt2(\xi_k''\cos k\cdot x+\eta_k''\sin k\cdot x).$$
  Then $f_\chi$ and $r$ are independent, $f_\chi+r$ has the law of $f_L$, and
  $$\mathbb Ef_\chi(x)f_\chi(y)=D^{-1}\sum_{k\in\mathbb Z^m}\chi(k/L)^2e^{ik\cdot(x-y)},\qquad \mathbb Er(x)r(y)=D^{-1}\sum_{k\in\Lambda_L}(1-\chi(k/L)^2)e^{ik\cdot(x-y)}.$$
- (c) $\lVert r\rVert_2^2=D^{-1}\sum_{\Lambda_L^+}b_k^2(\xi_k''^2+\eta_k''^2)$, and
  $$e_r:=\mathbb E\lVert r\rVert_2^2=D^{-1}\sum_{k\in\Lambda_L}(1-\chi(k/L)^2)\le D^{-1}\#(\Lambda_L\setminus(1-\eta)LB).$$
  Hence there is $L_S(\eta)$ with $e_r\le2m\eta$ for $L\ge L_S(\eta)$.
- (d) For $|\beta|\le2$: $\operatorname{Var}(L^{-|\beta|}\partial^\beta r(x))=D^{-1}\sum_{k\in\Lambda_L}(1-\chi(k/L)^2)(k^\beta/L^{|\beta|})^2\le e_r$.

*Proof.* (a) For both bodies $\bar B(0,a)\subset aB$, hence $tB+\bar B(0,a)\subset(t+a)B$. So $(1-\eta)B+\bar B(0,\frac\eta8)\subset(1-\frac\eta2)B$ gives
$\chi=1$ on $(1-\eta)B$, and $\operatorname{supp}\chi\subset(1-\frac\eta2)B+\bar B(0,\frac\eta8)\subset(1-\frac{3\eta}8)B$. Evenness follows from $B=-B$ and $\varphi$ even.

(b) Put $\xi_0=\xi_0'$ ($a_0=1$, $b_0=0$), $\xi_k=a_k\xi_k'+b_k\xi_k''$, $\eta_k=a_k\eta_k'+b_k\eta_k''$. These are i.i.d. $N(0,1)$, since $a_k^2+b_k^2=1$, and
$f_\chi+r$ is $f_L$ written with them. Independence is clear. For the covariances use $2\cos\theta=e^{i\theta}+e^{-i\theta}$ and $a_{-k}=a_k$ ($\chi$ even). Since
$\chi=0$ off $B$, the sum over $\Lambda_L$ equals the sum over $\mathbb Z^m$.

(c) The functions $1,\sqrt2\cos k\cdot x,\sqrt2\sin k\cdot x$ ($k\in\Lambda_L^+$) are orthonormal, and $D^{-1}\sum_{\Lambda_L}(1-a_k^2)=2D^{-1}\sum_{\Lambda_L^+}b_k^2$.
Since $1-\chi^2=0$ on $(1-\eta)B$ and $\le1$ elsewhere, the bound follows, and (E2) gives the limit $1-(1-\eta)^m\le m\eta$.

(d) Differentiate the covariance and use $|k^\beta|\le L^{|\beta|}$ ($|k_i|\le L$ on $LB$). $\square$

## 4. The periodization identity and the finite-range decomposition

Let $q=q_\eta=(2\pi)^{-m}\int\chi(\lambda)e^{i\lambda\cdot y}d\lambda$. It is real, even and Schwartz, with $\hat q:=\int q(y)e^{-i\lambda\cdot y}dy=\chi$. Let $W_L$ be
white noise on $\mathbb T_L$ (Lebesgue measure, $|\mathbb T_L|=V_L$). For $g\in\mathcal S(\mathbb R^m)$ put $g^{\rm per}(y)=\sum_{n\in\mathbb Z^m}g(y+2\pi Ln)$.

**Lemma P (periodization identity) [proved; new].**
- (a) $q^{\rm per}(y)=(2\pi L)^{-m}\sum_{\kappa\in\mathbb Z^m}\chi(\kappa/L)e^{i\kappa\cdot y/L}$, a finite sum.
- (b) $F^{(L)}(y):=W_L(q^{\rm per}(y-\cdot))$ is a.s. a trigonometric polynomial on $\mathbb T_L$, with
  $\mathbb EF^{(L)}(y)F^{(L)}(y')=(2\pi L)^{-m}\sum_\kappa\chi(\kappa/L)^2e^{i\kappa\cdot(y-y')/L}$.
- (c) With $c_L=((2\pi L)^m/D)^{1/2}$, the field $x\mapsto c_LF^{(L)}(Lx)$ on $\mathbb T^m$ has the law of $f_\chi$. Moreover
  $1\le c_L\le c_+:=(2\pi\sqrt m)^{m/2}$ by (E1).

*Proof.* (a) Poisson summation for the Schwartz function $q$ and the lattice $2\pi L\mathbb Z^m$, whose dual lattice for the characters $e^{i\xi\cdot y}$ is
$L^{-1}\mathbb Z^m$: $\sum_nq(y+2\pi Ln)=(2\pi L)^{-m}\sum_\kappa\hat q(\kappa/L)e^{i\kappa\cdot y/L}$, and $\hat q=\chi$ has compact support.

(b) By (a), $F^{(L)}(y)=(2\pi L)^{-m}\sum_\kappa\chi(\kappa/L)e^{i\kappa\cdot y/L}W_L(e^{-i\kappa\cdot(\cdot)/L})$ ($W_L$ extended complex-linearly), a finite sum. The
covariance is $\int_{\mathbb T_L}q^{\rm per}(y-z)q^{\rm per}(y'-z)dz$; insert (a), use that $q^{\rm per}$ is real, and use
$\int_{\mathbb T_L}e^{i(\kappa-\kappa')\cdot z/L}dz=V_L\delta_{\kappa\kappa'}$.

(c) $c_L^2(2\pi L)^{-m}=D^{-1}$, so by (b) and Lemma S(b) the two centred Gaussian fields have the same covariance. Both have continuous paths, so their
laws on $C(\mathbb T^m)$ coincide. Finally $c_L^2\ge(2\pi/3)^m\ge1$ and $c_L^2\le(2\pi)^mL^m/(L/\sqrt m)^m$. $\square$

**The probability space.** For each $L$ take $W_L$ and, independently, the variables $(\xi_k'',\eta_k'')$. Put $f_\chi(x):=c_LF^{(L)}(Lx)$, define $r$ as in
Lemma S, and set $f_L:=f_\chi+r$. By Lemmas S and P, $f_L$ has the law of the trigonometric ensemble; Theorems A and B concern only that law. Put
$u_L(y)=f_L(y/L)$ on $\mathbb T_L$. Since $[y]\mapsto[y/L]$ is a homeomorphism $\mathbb T_L\to\mathbb T^m$, we have $N(f_L)=N_{\mathbb T_L}(u_L)$, and
$$u_L=c_L\bigl(F^{(L)}+\tilde r\bigr),\qquad\tilde r(y):=c_L^{-1}r(y/L).\tag{4.1}$$
A tilde on a field on $\mathbb T_L$ denotes its $2\pi L$-periodic lift to $\mathbb R^m$ (e.g. $\tilde u_L=u_L\circ\pi_L$); for $\tilde r$ the formula already defines
the lift.

**Truncation.** Fix a radial $\theta\in C_c^\infty(\mathbb R^m)$ with $0\le\theta\le1$, $\theta=1$ on $B(0,1)$ and $\operatorname{supp}\theta\subset B(0,2)$. For $r\ge1$
let $\theta_r=\theta(\cdot/r)$, $q_r=q\theta_r$, $k_r=q(1-\theta_r)$, and
$$F_r(y)=W_L(q_r^{\rm per}(y-\cdot)),\qquad G_r(y)=W_L(k_r^{\rm per}(y-\cdot)),\qquad y\in\mathbb T_L .$$

**Lemma V (versions, finite range, stationarity) [proved].**
- (a) $F_r$ and $G_r$ have $C^3$ versions, with $\partial^\alpha F_r=W_L((\partial^\alpha q_r)^{\rm per}(y-\cdot))$ and $\partial^\alpha G_r=W_L((\partial^\alpha k_r)^{\rm per}(y-\cdot))$ a.s.
  ($|\alpha|\le3$), and $F^{(L)}=F_r+G_r$ everywhere, a.s.
- (b) For closed $E\subset\mathbb T_L$, $F_r|_E$ is $\mathcal F(E+\bar B(0,2r))$-measurable. Hence restrictions of $F_r$ to finitely many closed sets at
  mutual distances $>4r$ in $\mathbb T_L$ are mutually independent: their $2r$-neighbourhoods are pairwise disjoint.
- (c) $(F_r,G_r,\tilde r)$ is stationary on $\mathbb T_L$, and $\tilde r$ is independent of $(F_r,G_r)$.

*Proof.* (a) T7 with $E=\mathbb T_L$ and $h_y=q_r^{\rm per}(y-\cdot)$: $y\mapsto h_y$ is $C^\infty$ into $L^2(\mathbb T_L)$ with
$\partial^\alpha_yh_y=(\partial^\alpha q_r)^{\rm per}(y-\cdot)$ (termwise differentiation; $q$ is Schwartz). Likewise for $k_r$. Since $q^{\rm per}=q_r^{\rm per}+k_r^{\rm per}$,
$F^{(L)}-F_r-G_r$ vanishes a.s. on a countable dense set, and it is continuous.

(b) $\operatorname{supp}q_r^{\rm per}\subset\pi_L(\bar B(0,2r))$; apply the last clause of T7 and use the countable dense subset of $E$.

(c) $W_L$ is translation invariant in law. The law of $\tilde r$ is invariant under translations, since $(\xi_k'',\eta_k'')$ is rotation invariant in each
pair. Independence holds by construction. $\square$

## 5. The boundary-shell remainder $r$: Plancherel–Pólya and chi-square

**Lemma PP (Plancherel–Pólya bad-cell bound) [proved; new in this form].** Let $\phi\in H_L$ ($L\ge1$) and $\phi_L(y)=\phi(y/L)$. Let $\mathcal U$ be a
family of closed axis-parallel unit cubes in $\mathbb R^m$ with pairwise disjoint interiors, all contained in $a+[0,2\pi L]^m$ for some $a$. Then
$$\sum_{U\in\mathcal U}\sup_U|\phi_L|^2\le4^m\,V_L\,\lVert\phi\rVert_2^2 .$$

*Proof.* (i) For a closed unit cube $U$ and $\psi\in C^m(U)$: $\sup_U|\psi|\le\sum_{\alpha\in\{0,1\}^m}\int_U|\partial^\alpha\psi|$. For $g\in C^1[0,1]$ and $s,t\in[0,1]$,
$|g(t)|\le|g(s)|+\int_0^1|g'|$; integrating in $s$ gives $|g(t)|\le\int_0^1(|g|+|g'|)$. Apply this in $x_1$, then in $x_2$ to each of the resulting
integrands $\psi(s_1,x_2,\dots)$ and $\partial_1\psi(s_1,x_2,\dots)$, and so on; after $m$ steps every term is $\int_U|\partial^\alpha\psi|$ with
$\alpha\in\{0,1\}^m$. By Cauchy–Schwarz ($2^m$ terms, $|U|=1$): $\sup_U|\psi|^2\le2^m\sum_\alpha\int_U|\partial^\alpha\psi|^2$.

(ii) Sum over $\mathcal U$: $\sum_U\sup_U|\phi_L|^2\le2^m\sum_\alpha\int_{a+[0,2\pi L]^m}|\partial^\alpha\phi_L|^2$. Now $\partial^\alpha\phi_L(y)=L^{-|\alpha|}(\partial^\alpha\phi)(y/L)$.
By periodicity, $\int_{a+[0,2\pi L]^m}|\partial^\alpha\phi_L|^2=L^{m-2|\alpha|}(2\pi)^m\lVert\partial^\alpha\phi\rVert_2^2$. By Parseval and $|k^\alpha|\le L^{|\alpha|}$
($\alpha\in\{0,1\}^m$, $k\in\Lambda_L$), this is $\le V_L\lVert\phi\rVert_2^2$. Summing over the $2^m$ multi-indices gives the claim. $\square$

**Lemma X (chi-square) [proved].** If $e_r\le\tau/4$, then $\mathbb P\{\lVert r\rVert_2^2\ge\tau\}\le e^{-D\tau/8}$.

*Proof.* With $\theta=D/4$, each term of $\lVert r\rVert_2^2=\sum_{\Lambda_L^+}(b_k^2/D)(\xi_k''^2+\eta_k''^2)$ has $\theta b_k^2/D\le\frac14$. Then
$$\log\mathbb Ee^{\theta\lVert r\rVert^2}=-\sum_{\Lambda_L^+}\log(1-b_k^2/2)\le\sum_{\Lambda_L^+}b_k^2=De_r/2,$$
using $-\log(1-x)\le2x$ on $[0,\frac12]$. By Chernoff, $\mathbb P\{\lVert r\rVert^2\ge\tau\}\le e^{-D\tau/4+De_r/2}\le e^{-D\tau/8}$. $\square$

## 6. The remainder $G_r$, uniformly in $L$

Let $Q_\alpha=C_\theta\sum_{\gamma\le\alpha}|\partial^\gamma q|$ with $C_\theta=8\max_{|\gamma|\le3}\max(1,\lVert\partial^\gamma\theta\rVert_\infty)$. By the Leibniz rule, since
$\partial^\beta(1-\theta_r)$ vanishes on $B(0,r)$ and $|\partial^\beta\theta_r|\le\lVert\partial^\beta\theta\rVert_\infty$ for $r\ge1$, we have $|\partial^\alpha k_r|\le Q_\alpha\mathbf 1_{\{|z|\ge r\}}$
for $|\alpha|\le3$. Let $\kappa^*=|q|\star|q|$, $\kappa^*(w)=\int|q(w+z)||q(z)|dz$, and $\Psi(\rho)=\sup_{|w|_\infty\ge\rho}\kappa^*(w)$.

**Lemma G [proved; new].** For $L\ge1$, $r\ge1$:
- (a) **Variances.** For $|\alpha|\le3$ and $y\in\mathbb T_L$:
  $$\operatorname{Var}\partial^\alpha G_r(y)\le v(r):=\max_{|\alpha|\le3}A_m\lVert(1+|\cdot|)^{m+1}Q_\alpha\rVert_\infty\int_{|z|\ge r}Q_\alpha\to0\quad(r\to\infty),$$
  with $A_m=1+\sum_{n\ne0}(1+\pi|n|_\infty)^{-m-1}$.
- (b) **One tile.** For a closed cube $Q$ of integer side $s$, $p=2m$, $|\alpha|\le1$:
  $\mathbb E\sup_Q|\partial^\alpha\tilde G_r|^p\le C_{M,m}(m+1)c_p\,s^mv(r)^{p/2}$, with $c_p=\mathbb E|Z|^p$. Hence
  $m_r(s):=(\mathbb E\sup_Q\tilde G_r^2)^{1/2}\le(C_{M,m}(m+1)c_p)^{1/p}s^{1/2}v(r)^{1/2}$, and for every $a>0$,
  $\mathbb P\{\sup_Q|\tilde G_r|\ge a\}+\mathbb P\{\sup_Q|\nabla\tilde G_r|\ge a\}\to0$ as $r\to\infty$, uniformly in $L\ge1$ and in the position of $Q$.
- (c) **Row sums.** Let $(Q_j)_{j\in J}$ be closed cubes of side $s\ge1$ with disjoint interiors, all contained in $a+[0,2\pi L]^m$. Then for every $j$:
  $$\sum_{k\in J}\sup_{x\in Q_j,y\in Q_k}|\mathbb E\tilde G_r(x)\tilde G_r(y)|\le\sigma_*^2:=\sum_{t\ge0}(2t+5)^m\Psi(t)<\infty .$$
  $\sigma_*^2$ depends only on $q$, i.e. on $\eta$.

*Proof.* (a) By Lemma V(a) and the isometry, $\operatorname{Var}\partial^\alpha G_r(y)=\lVert g^{\rm per}\rVert^2_{L^2(\mathbb T_L)}$ with $g=\partial^\alpha k_r$. Unfolding one factor,
$$\lVert g^{\rm per}\rVert^2_{L^2(\mathbb T_L)}=\int_{\mathbb R^m}g\,g^{\rm per}\le\lVert g\rVert_1\sup_y\sum_n|g(y+2\pi Ln)| .$$
Here $\lVert g\rVert_1\le\int_{|z|\ge r}Q_\alpha$. For $|y|_\infty\le\pi L$ and $n\ne0$, $|y+2\pi Ln|\ge\pi L|n|_\infty\ge\pi|n|_\infty$, so
$\sum_n|g(y+2\pi Ln)|\le A_m\lVert(1+|\cdot|)^{m+1}Q_\alpha\rVert_\infty$.

(b) $Q$ is the union of $s^m$ closed unit cubes. Apply T4 to $\phi=\partial^\alpha\tilde G_r\in C^1$ on each, take expectations (Fubini), and use
$\mathbb E|Y|^p=c_p(\operatorname{Var}Y)^{p/2}$ with (a) (orders $\le2$). Then $\mathbb E\sup_QG^2\le(\mathbb E\sup_Q|G|^p)^{2/p}$, and Markov's inequality with
$|\nabla\phi|\le\sqrt m\max_i|\partial_i\phi|$ gives the probability bounds.

(c) Unfolding as in (a), $\mathbb E\tilde G_r(x)\tilde G_r(y)=\sum_n\int k_r(x-z)k_r(y+2\pi Ln-z)dz$, so its modulus is at most $\sum_n\kappa^*(x-y-2\pi Ln)$
(using $|k_r|\le|q|$). The cubes $Q_k+2\pi Ln$ ($k\in J$, $n\in\mathbb Z^m$) have pairwise disjoint interiors: their interiors lie in the disjoint open cubes
$a+2\pi Ln+(0,2\pi L)^m$, and within one such cube they are disjoint by assumption. Hence the row sum is at most $\sum_P\Psi(d_P)$ over a family of
interior-disjoint closed cubes $P$ of side $s$, where $d_P=\operatorname{dist}_\infty(Q_j,P)$. A cube with $d_P<(t+1)s$ lies in a cube of side $(2t+5)s$
around $Q_j$, so at most $(2t+5)^m$ cubes have $d_P\in[ts,(t+1)s)$. With $\Psi$ nonincreasing and $s\ge1$, the row sum is
$\le\sum_t(2t+5)^m\Psi(t)$. Finally, $|q|\le A(1+|z|)^{-m-2}$, and splitting $\int|q(w+z)||q(z)|dz$ according to $|z|\ge|w|/2$ or $|w+z|\ge|w|/2$ gives
$\kappa^*(w)\le2^{m+3}A^2c_{m+2}(1+|w|)^{-m-2}$, where $c_N=\int(1+|z|)^{-N}dz$ (as in P Lemma 4.2). So $\Psi(t)\le C(1+t)^{-m-2}$ and the series converges.
$\square$

## 7. The local limit and the means of the tile counts

**Lemma C (spectral white-noise coupling) [proved; new].** Let $W_1,W_2$ be independent white noises on $\mathbb R^m$. For $L\ge1$ let $C_k^L=k/L+L^{-1}[-\frac12,\frac12)^m$
and $\zeta_k^{(i)}=L^{m/2}W_i(C_k^L)$, i.i.d. $N(0,1)$ over $k\in\mathbb Z^m$, $i=1,2$. Put
$$u^\sharp_L(y)=D^{-1/2}\sum_{k\in\Lambda_L}\bigl[\zeta_k^{(1)}\cos(k\cdot y/L)+\zeta_k^{(2)}\sin(k\cdot y/L)\bigr],\qquad F_\Lambda(y)=W_1(h^c_y)+W_2(h^s_y),$$
with $h^c_y(\lambda)=|B|^{-1/2}\mathbf 1_B(\lambda)\cos(\lambda\cdot y)$ and $h^s_y$ the same with $\sin$. This is a separate probability space; only laws are
transferred from it.
- (a) $F_\Lambda$ has a $C^3$ version; it is centred, stationary, with covariance $k_\Lambda$.
- (b) $u^\sharp_L$ has the law of the lift $\tilde u_L=u_L\circ\pi_L$ of §4, as a random element of $C^3(\mathbb R^m)$. Consequently, for every bounded open $U$
  and $\mu>0$, $N(u^\sharp_L;U)$ and $N(\tilde u_L;U)$ have the same law, and so do the indicators of $\{\mathrm{Crit}_\mu(\cdot;\bar U)\ne\varnothing\}$. For the counts
  this follows from the proof of T2(d): on the full-measure event that there are no singular zeros on $\bar U$ (Lemma R(a)),
  $\{N(\Phi;U)\ge k\}=\{\Phi|_{\bar U}\in\operatorname{int}L_k\}$, with $L_k=\{v\in C(\bar U):N(v;U)\ge k\}$.
- (c) For every closed cube $Q$ and $a>0$: $\mathbb P\{\lVert u^\sharp_L-F_\Lambda\rVert_{C^2(Q)}\ge a\}\to0$ as $L\to\infty$, where
  $\lVert g\rVert_{C^2(Q)}=\max_{|\alpha|\le2}\sup_Q|\partial^\alpha g|$.

*Proof.* (a) T7 on $E=\mathbb R^m\times\{1,2\}$: $y\mapsto h_y$ is $C^\infty$ into $L^2$ with bounded derivatives. The covariance is
$|B|^{-1}\int_B\cos(\lambda\cdot(y-y'))d\lambda=k_\Lambda(y-y')$.

(b) Its covariance is $D^{-1}\sum_{\Lambda_L}\cos(k\cdot(y-y')/L)=K_L((y-y')/L)$, which is that of $\tilde u_L$. Both fields are centred Gaussian with smooth
paths, so the laws on $C(\mathbb R^m)$ coincide. Derivatives are limits of difference quotients along countable sets, so the laws of the 3-jets coincide too.

(c) $u^\sharp_L(y)=W_1(h^{c,L}_y)+W_2(h^{s,L}_y)$ with $h^{c,L}_y(\lambda)=|B_L|^{-1/2}\mathbf 1_{B_L}(\lambda)\cos(\kappa_L(\lambda)\cdot y)$. Here $B_L=\bigcup_{\Lambda_L}C_k^L$,
$|B_L|=D/L^m$, and $\kappa_L(\lambda)=k/L$ on $C_k^L$ ($k\in\mathbb Z^m$), so $|\kappa_L(\lambda)-\lambda|\le\sqrt m/(2L)$. For $|\alpha|\le3$, $\operatorname{Var}\partial^\alpha(u^\sharp_L-F_\Lambda)(y)$ is the
sum of $\lVert\partial^\alpha_y(h^{c,L}_y-h^c_y)\rVert^2$ and the corresponding sine term. Write
$$h^{c,L}_y-h^c_y=(|B_L|^{-1/2}-|B|^{-1/2})\mathbf 1_{B_L}\cos(\kappa_L\cdot y)+|B|^{-1/2}(\mathbf 1_{B_L}-\mathbf 1_B)\cos(\kappa_L\cdot y)+|B|^{-1/2}\mathbf 1_B(\cos(\kappa_L\cdot y)-\cos(\lambda\cdot y)),$$
and the same after $\partial^\alpha_y$. All frequencies lie in the fixed compact $B+\bar B(0,\sqrt m)$, and the mean value theorem in the frequency gives
$|\partial^\alpha_y\cos(\kappa\cdot y)-\partial^\alpha_y\cos(\lambda\cdot y)|\le C_\alpha(1+|y|)|\kappa-\lambda|$. So the variance is at most
$$C\bigl[(|B_L|^{-1/2}-|B|^{-1/2})^2|B_L|+|B_L\triangle B|+(1+|y|)^2L^{-2}\bigr]\to0,$$
uniformly on compacts ((E2); $B_L\triangle B$ lies in the $\frac{\sqrt m}{2L}$-neighbourhood of $\partial B$). Enlarge $Q$ to a cube of integer side and apply T4 on its unit
cubes to $\partial^\alpha(u^\sharp_L-F_\Lambda)$, $|\alpha|\le2$, which needs variances of orders $\le3$. Then $\mathbb E\lVert u^\sharp_L-F_\Lambda\rVert^p_{C^2(Q)}\to0$, and
Markov's inequality concludes. $\square$

**Lemma M (tile counts of $f_L$) [proved].** Let $s\in\mathbb N$, $s\ge8$, $Q^{--}=\Lambda^\circ(0,s-4)$, $M\in\mathbb N$. Then
$$\liminf_{L\to\infty}\mathbb E\min(N(\tilde u_L;Q^{--}),M)\ge\mathbb E\min(N(F_\Lambda;Q^{--}),M).$$
Both counts are random variables by T2(d), using Lemma R(a) and (F2).

*Proof.* By Lemma C(b) the left side does not change if $\tilde u_L$ is replaced by $u^\sharp_L$. Let $L_l\to\infty$, and let $\underline a$ be the liminf of the
left side along $(L_l)$. Pass to a subsequence along which the expectations converge to $\underline a$ and, by Lemma C(c), $u^\sharp_{L_l}\to F_\Lambda$
uniformly on $\overline{Q^{--}}$ a.s. Almost surely $|F_\Lambda|+|\nabla F_\Lambda|>0$ on $\overline{Q^{--}}$ (F2). Then T2(c) gives
$\liminf_lN(u^\sharp_{L_l};Q^{--})\ge N(F_\Lambda;Q^{--})$ a.s., and Fatou's lemma for the $[0,M]$-valued truncations gives
$\underline a\ge\mathbb E\min(N(F_\Lambda;Q^{--}),M)$. Since the sequence was arbitrary, the claim follows. $\square$

**Lemma U (near-critical points, uniformly) [proved].** For every closed cube $Q$ and $\varepsilon_0>0$ there are $\mu_0>0$ and $L_U$ with
$\mathbb P\{\mathrm{Crit}_\mu(\tilde u_L;Q)\ne\varnothing\}\le\varepsilon_0$ for all $\mu\le\mu_0$ and $L\ge L_U$.

*Proof.* By Lemma C(b) it suffices to prove this for $u^\sharp_L$. By (F2) choose $\mu_0$ with $\mathbb P\{\mathrm{Crit}_{2\mu_0}(F_\Lambda;Q)\ne\varnothing\}\le\varepsilon_0/2$.
On the event $\{\sup_Q|u^\sharp_L-F_\Lambda|<\mu_0,\ \sup_Q|\nabla(u^\sharp_L-F_\Lambda)|<\mu_0\}$ we have
$\mathrm{Crit}_\mu(u^\sharp_L;Q)\subset\mathrm{Crit}_{2\mu_0}(F_\Lambda;Q)$ for $\mu\le\mu_0$. By Lemma C(c), this event has probability $\ge1-\varepsilon_0/2$ for
$L\ge L_U$. $\square$

For a tile $Q_j=\Lambda(sj,s)$ ($j\in\mathbb Z^m$) let $Q_j^-=\Lambda^\circ(sj,s-2)$, and for $\mu\in(0,1]$, $M\in\mathbb N$ put
$$X_j=\min\Bigl(M,\ \mathbf 1\bigl[\mathrm{Crit}_\mu(\tilde F_r;Q_j)=\varnothing\bigr]\cdot N(\tilde F_r;Q_j^-)\Bigr).$$
By T2(a),(d), $X_j$ is a $[0,M]$-valued random variable and a function of $F_r|_{\pi_L(Q_j)}$ (for $s<2\pi L$).

**Proposition T (means of the truncated tile counts) [proved; new].** Let $0<\eta'\le\nu_\Lambda/8$.
1. There are $s\in\mathbb N$ ($s\ge8$), $M\in\mathbb N$ ($M\ge\eta's^m$), $\mu\in(0,1]$ and $L_2$, depending only on $(m,B,\eta')$.
2. Then there is $\eta_T\in(0,\frac12]$, depending only on $(m,B,\eta',s,M,\mu)$.
3. For every $\eta\in(0,\eta_T]$ there are $L_3(\eta)\ge\max(L_2,L_S(\eta))$ and $r_T(\eta)$ such that for all $L\ge L_3(\eta)$, $r\ge r_T(\eta)$ and
   $j\in\mathbb Z^m$, with the fields built from $\chi_\eta$:
   $$\mathbb EX_j\ge(\nu_\Lambda-3\eta')s^m .$$

*Proof.* The choices are made in this order.
1. By NS16 Theorem 1 ($L^1$ convergence, $S=\Lambda^\circ(0,1)$) and $((s-4)/s)^m\to1$, choose $s$ with $\mathbb EN(F_\Lambda;\Lambda^\circ(0,s-4))\ge(\nu_\Lambda-\eta')s^m$
   (and finite).
2. By monotone convergence choose $M\ge\eta's^m$ with $\mathbb E\min(N(F_\Lambda;\Lambda^\circ(0,s-4)),M)\ge(\nu_\Lambda-2\eta')s^m$.
3. By Lemma M choose $L_1$ with $\mathbb E\min(N(\tilde u_L;Q^{--}),M)\ge(\nu_\Lambda-\frac52\eta')s^m$ for $L\ge L_1$.
4. By Lemma U, with $Q=\Lambda(0,s)$ and $\varepsilon_0=\eta's^m/(10M)$, put $\mu=\min(1,\mu_0/(2c_+))$ and $L_2=\max(L_1,L_U)$. Since $1\le c_L\le c_+$,
   $\mathrm{Crit}_{2\mu}(\tilde u_L/c_L;Q)\subset\mathrm{Crit}_{2c_+\mu}(\tilde u_L;Q)$, so $\mathbb P\{\mathrm{Crit}_{2\mu}(\tilde u_L/c_L;Q)\neq\varnothing\}\le\eta's^m/(10M)$ for
   $L\ge L_2$.
5. By Lemma S(d), $\operatorname{Var}\partial^\beta\tilde r\le c_L^{-2}e_r\le2m\eta$ for $|\beta|\le2$ and $L\ge L_S(\eta)$. By T4 on the $s^m$ unit cubes of $Q$,
   $\mathbb E\sup_Q|\partial^\alpha\tilde r|^p\le C_{M,m}(m+1)c_ps^m(2m\eta)^{m}$ for $|\alpha|\le1$. Choose $\eta_T$ such that for $\eta\le\eta_T$ and
   $L\ge L_S(\eta)$, Markov's inequality gives $\mathbb P\{\sup_Q|\tilde r|\ge\mu/2\}+\mathbb P\{\sup_Q|\nabla\tilde r|\ge\mu/2\}\le\eta's^m/(10M)$.
6. Given $\eta$, Lemma G(b) gives $r_T(\eta)$ such that for $r\ge r_T$ and all $L\ge1$,
   $\mathbb P\{\sup_Q|\tilde G_r|\ge\mu/2\}+\mathbb P\{\sup_Q|\nabla\tilde G_r|\ge\mu/2\}\le\eta's^m/(10M)$. Put $L_3(\eta)=\max(L_2,L_S(\eta))$.

Let $L\ge L_3(\eta)$ and $r\ge r_T(\eta)$. By stationarity (Lemma V(c)) take $j=0$. Let $v=\tilde u_L/c_L=\tilde F_r+\tilde G_r+\tilde r$ (by (4.1) and Lemma V(a)),
and let
$$\mathcal B=\{\mathrm{Crit}_{2\mu}(v;Q)=\varnothing\}\cap\{\sup_Q|\tilde G_r+\tilde r|<\mu\}\cap\{\sup_Q|\nabla(\tilde G_r+\tilde r)|<\mu\}.$$
By steps 4–6, $\mathbb P(\mathcal B^c)\le3\eta's^m/(10M)<\eta's^m/(2M)$. On $\mathcal B$:
- (i) $\mathrm{Crit}_\mu(\tilde F_r;Q)=\varnothing$: at each $x\in Q$, $|v(x)|>2\mu$ or $|\nabla v(x)|>2\mu$, and subtracting $\tilde G_r+\tilde r$ loses less than $\mu$.
- (ii) For every component $\Gamma$ of $Z(v)$ contained in $Q^{--}$, T1 applies with $u=v$, $g=-(\tilde G_r+\tilde r)$, thresholds $(2\mu,2\mu)$ and $\ell=1$. Here
  $W_\Gamma\subset\Lambda^\circ(0,s-2)=Q^-\subset Q$, (a) holds since $\mathrm{Crit}_{2\mu}(v;Q)=\varnothing$, and (b) since $\sup_Q|g|<\mu$. This gives distinct
  components $C_\Gamma\subset Q^-$ of $Z(v+g)=Z(\tilde F_r)$.

Hence $X_0\ge\min(N(v;Q^{--}),M)=\min(N(\tilde u_L;Q^{--}),M)$ on $\mathcal B$ ($c_L>0$), and
$$\mathbb EX_0\ge\mathbb E\min(N(\tilde u_L;Q^{--}),M)-M\,\mathbb P(\mathcal B^c)\ge(\nu_\Lambda-\tfrac52\eta')s^m-\tfrac12\eta's^m=(\nu_\Lambda-3\eta')s^m .\qquad\square$$

The proposition is applied to $f_L$ itself, through $\tilde u_L$. The Nazarov–Sodin constant is used only for the fixed limit field $F_\Lambda$, never for
$F_r$ or for a field depending on $\eta$, so no continuity of $\nu$ in the spectral measure is needed.

## 8. Proof of Theorem A

The event shrinks as $\varepsilon$ grows and is empty for $\varepsilon\ge\nu_\Lambda$, so assume $0<\varepsilon\le\nu_\Lambda/2$ and put $\eta'=\varepsilon/8$. Choose, in
this order (each choice depends only on $m,B,\varepsilon$ and the previous ones):
- (P1) $s,M,\mu,L_2$ and $\eta_T$ from Proposition T; $\delta=\eta's^m/M\in(0,1]$.
- (P2) $\tau=\mu^2\delta/(16\cdot4^ms^m)$.
- (P3) $\eta\in(0,\eta_T]$ with $2m\eta\le\tau/4$. Fix $\chi=\chi_\eta$, $q=q_\eta$, and $\sigma_*^2$ from Lemma G(c).
- (P4) $r\ge r_T(\eta)$ with $m_r(s)\le\mu\sqrt\delta/(4\sqrt2)$ (Lemma G(b)), and $p=\lceil4r/s\rceil+2$.
- (P5) $L_0\ge L_3(\eta)$ with $2\pi L_0\ge2mps(1+\nu_\Lambda/\eta')$.

Let $L\ge L_0$ and $K=p\lfloor2\pi L/(sp)\rfloor$, so $p\le K$, $Ks\le2\pi L$ and $Ks>2\pi L-ps$. Let $J=\{0,\dots,K-1\}^m$, $Q_j=\Lambda(sj,s)$ and
$Q_j^-=\Lambda^\circ(sj,s-2)$.

*Geometry of the tiles.*
- (g1) The $Q_j$ have disjoint interiors, and $\bigcup_jQ_j=[-\frac s2,Ks-\frac s2]^m\subset a+[0,2\pi L]^m$ with $a=-\frac s2\mathbf 1$; each $Q_j$ is the union of
  $s^m$ unit cubes. Hence the open sets $\pi_L(\operatorname{int}Q_j)$ are pairwise disjoint and $s<2\pi L$.
- (g2) $|J|s^m=(Ks)^m\ge(2\pi L-ps)^m\ge V_L(1-\frac{mps}{2\pi L})$. By (P5), $|J|s^m\ge V_L/2$ and $V_L-|J|s^m\le\frac{\eta'}{\nu_\Lambda}V_L$.
- (g3) Colour classes $J_b=\{j\in J:j\equiv b\bmod p\}$, $b\in\{0,\dots,p-1\}^m$, give $P=p^m$ classes. Let $j\ne k$ be in one class, $x\in Q_j$, $y\in Q_k$, and pick a
  coordinate $i$ with $j_i\ne k_i$. Then $|j_i-k_i|\in[p,K-p]$, so $(p-1)s\le|x_i-y_i|\le(K-p+1)s$. For $n_i\ne0$,
  $|x_i-y_i+2\pi Ln_i|\ge2\pi L-|x_i-y_i|\ge(p-1)s$. Hence $\operatorname{dist}_{\mathbb T_L}(\pi_L(Q_j),\pi_L(Q_k))\ge(p-1)s\ge4r+s>4r$.

*Deterministic step.* Let $D_G=\#\{j\in J:\sup_{Q_j}|\tilde G_r|\ge\mu/2\}$ and $D_R=\#\{j\in J:\sup_{Q_j}|\tilde r|\ge\mu/2\}$. Let $j$ satisfy
$\sup_{Q_j}|\tilde G_r|<\mu/2$, $\sup_{Q_j}|\tilde r|<\mu/2$ and $\mathrm{Crit}_\mu(\tilde F_r;Q_j)=\varnothing$. For each component $\Gamma$ of $Z(\tilde F_r)$ contained in
$Q_j^-$, T1 applies with $u=\tilde F_r$, $g=\tilde G_r+\tilde r$, thresholds $(\mu,\mu)$ and $\ell=1$: $W_\Gamma\subset\operatorname{int}Q_j$, (a) holds as
$\mathrm{Crit}_\mu(\tilde F_r;Q_j)=\varnothing$, and (b) holds as $\sup_{Q_j}|g|<\mu$. It gives distinct components inside $\operatorname{int}Q_j$ of
$Z(\tilde F_r+\tilde G_r+\tilde r)=Z(\tilde u_L)$. So $N(\tilde u_L;\operatorname{int}Q_j)\ge X_j$.

If $\mathrm{Crit}_\mu(\tilde F_r;Q_j)\ne\varnothing$ then $X_j=0$, and always $0\le X_j\le M$. Hence $N(\tilde u_L;\operatorname{int}Q_j)\ge X_j-M\mathbf 1[j\text{ bad}]$,
where bad means $\sup_{Q_j}|\tilde G_r|\ge\mu/2$ or $\sup_{Q_j}|\tilde r|\ge\mu/2$. By T3, (g1) and T2(b) on $\mathbb T_L$,
$$N(f_L)=N_{\mathbb T_L}(u_L)\ge\sum_{j\in J}N_{\mathbb T_L}(u_L;\pi_L(\operatorname{int}Q_j))=\sum_{j\in J}N(\tilde u_L;\operatorname{int}Q_j)\ge\sum_{j\in J}X_j-M(D_G+D_R).\tag{8.1}$$

*Probabilistic step.*
- (i) **Hoeffding.** The $X_j$ take values in $[0,M]$ and have the common mean $\mathbb EX_0\ge(\nu_\Lambda-3\eta')s^m$ (stationarity and Proposition T, since
  $L\ge L_3(\eta)$, $r\ge r_T(\eta)$). Within a class $J_b$ they are independent, by Lemma V(b) and (g3). By T5 with $t=\eta's^m$:
  $$\mathbb P\Bigl\{\sum_JX_j\le|J|(\mathbb EX_0-\eta's^m)\Bigr\}\le\exp\Bigl(-\frac{2\eta'^2s^{2m}|J|}{p^mM^2}\Bigr).$$
- (ii) **Bad tiles for $G_r$.** Apply T6 with $H=G_r$, $E_j=\pi_L(Q_j)$, threshold $\mu/2$ and fraction $\delta/2$. Here
  $m_H=m_r(s)\le\frac12\cdot\frac\mu2\sqrt{\delta/2}$ by (P4), and $\sigma_H^2\le\sigma_*^2$ by Lemma G(c) and (g1). So
  $\mathbb P\{D_G\ge\frac\delta2|J|\}\le\exp(-\mu^2\delta|J|/(64\sigma_*^2))$.
- (iii) **Bad tiles for $r$.** Each bad tile contributes at least $\mu^2/4$ to $\sum_j\sup_{Q_j}|\tilde r|^2$. Lemma PP on the $s^m|J|$ unit cubes of (g1), and
  $c_L\ge1$, give
  $$D_R\le\frac4{\mu^2}\sum_j\sup_{Q_j}|\tilde r|^2\le\frac{4^{m+1}}{\mu^2}V_L\lVert r\rVert_2^2 .$$
  On $\{\lVert r\rVert_2^2<\tau\}$ this gives $D_R<\frac{4^{m+1}\tau}{\mu^2}V_L=\frac{\delta V_L}{4s^m}\le\frac\delta2|J|$ by (g2). By Lemma X, which applies because
  $e_r\le2m\eta\le\tau/4$ for $L\ge L_S(\eta)$, $\mathbb P\{\lVert r\rVert_2^2\ge\tau\}\le e^{-D\tau/8}$.

*Conclusion.* Outside the three exceptional events, (8.1) gives
$$N(f_L)\ge|J|s^m(\nu_\Lambda-4\eta')-M\delta|J|=|J|s^m(\nu_\Lambda-5\eta')\ge(\nu_\Lambda-5\eta')V_L-\eta'V_L>(\nu_\Lambda-\varepsilon)V_L,$$
using (g2). By (g2) and (E1), $|J|\ge(2\pi)^mL^m/(2s^m)$ and $D\ge m^{-m/2}L^m$, so for $L\ge L_0$
$$\mathbb P\{N(f_L)<(\nu_\Lambda-\varepsilon)V_L\}\le3e^{-cL^m},\qquad c=\min\Bigl\{\frac{(2\pi)^m\eta'^2s^m}{p^mM^2},\ \frac{(2\pi)^m\mu^2\delta}{128\sigma_*^2s^m},\
\frac{\tau}{8m^{m/2}}\Bigr\}.$$
The event lies in the union of the exceptional events (and $N(f_L)$ is a random variable by Lemma R(c)). For $1\le L<L_0$ the probability is
$\le1\le e^{cL_0^m}e^{-cL^m}$. Theorem A holds with $C=\max(3,e^{cL_0^m})$, and $c,C$ depend only on $m,B,\varepsilon$. $\blacksquare$

*Which tools carry the dimension.* The argument of §§3–8 is dimension-free. Its only inputs that depend on $m$ are T1, T2, T4 and T6. T3, T5 and T7
are dimension-free, and T7 uses the moment of order $2m$ in Kolmogorov–Chentsov. For $m=2$ all inputs are taken from the verified planar paper P
(stage 1, completed 06:14 AM PST).

*Stage 2: the hypotheses of the transplanted tools for $m\ge3$* (checked from 06:14 AM PST against the statements in K §§8–9, which
`targets/kostlan-lower-tail/AUDIT.md` lists as VALID).
- **K 9.1 (= T1).** Requires $u\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$, a compact component $\Gamma$, (a) on $W_\Gamma$, and (b) $\sup_{W_\Gamma}|g|<\mu$; it
  concludes the same as P Lemma 3.1, with "closed curve" replaced by "embedded hypersurface". It is used twice:
  - in Proposition T with $u=v=\tilde u_L/c_L$ ($C^\infty$) and $g=-(\tilde G_r+\tilde r)$ (continuous);
  - in §8 with $u=\tilde F_r$ ($C^3$, Lemma V(a)) and $g=\tilde G_r+\tilde r$.

  In both uses $\Gamma$ is a component of $Z(u)$ contained in a bounded open cube, hence compact (components of closed sets are closed), and (a), (b)
  are verified in place.
- **K 9.2 (= T2).** (a) and (b) are purely topological and set-theoretic; (b) is used on $\mathbb T_L$, where it holds verbatim. (c) requires
  $u\in C^2$ with $|u|+|\nabla u|>0$ on $\bar U$: it is used for $u=F_\Lambda$ ($C^3$; (F2)) in Lemma M. (d) requires $C^2$ paths and a.s. no singular
  zeros on $\bar U$: it is used for $\tilde u_L$ and $u^\sharp_L$ (Lemma R(a)), for $F_\Lambda$ ((F2)), and for the truncated counts $X_j$, where the
  indicator of $\{\mathrm{Crit}_\mu(\tilde F_r;Q_j)=\varnothing\}$ plays the role of $\Omega'$, exactly as stated in K 9.2(d).
- **K 8.4 (= T3).** Requires an open $V\subset\mathbb R^m$, a homeomorphism $Y$ of $V$ onto an open set, $g$ continuous, and $U$ open with $\bar U\subset V$
  compact. We take $Y=\pi_L|_V$, with $V$ the open cube concentric with $Q_j$ of side $\frac12(s+2\pi L)\in(s,2\pi L)$, on which $\pi_L$ is injective,
  continuous and open, and $U=\operatorname{int}Q_j$. The proof (K 8.4, via 9.2(a)) uses only these properties, so it applies verbatim with $\mathbb S^m$
  replaced by $\mathbb T_L$.
- **K 9.3 (= T4, $p=2m$).** Requires closed unit cubes and $\phi\in C^1$. It is applied to:
  - $\partial^\alpha\tilde G_r$ and $\partial^\alpha\tilde r$ with $|\alpha|\le1$ (both $C^2$);
  - $\partial^\alpha(u^\sharp_L-F_\Lambda)$ with $|\alpha|\le2$ ($C^3$ versions, Lemma C(a)).

  The moments of orders $\le3$ come from Lemma G(a), Lemma S(d) and the proof of Lemma C(c).
- **K 9.5 (= T6).** Requires compact sets $E_j$ in a metric space, a centred Gaussian $H$ with continuous paths, and $\mu\sqrt\delta\ge2m_H$. We take
  $T=\mathbb T_L$, $E_j=\pi_L(Q_j)$ and $H=G_r$, with $m_H=m_r(s)$ by stationarity and $\sigma_H^2\le\sigma_*^2$ by Lemma G(c). The condition is (P4).
- **P Lemma 2.5 (= T5; K 9.4 is the same with unequal means).** Dimension-free; requires $[0,M]$-valued variables with a common mean and
  independence within each class. Both are checked in step (i).
- **NS16 inputs.** Theorems 1 and 3, Lemma 6 and Appendix C are stated for all dimensions, and (F1)–(F3) and Lemma 1.1 were checked for general
  $m$.

No other step uses the dimension: Lemmas S, P, V, PP, X, G, C, M, U, Proposition T and the assembly are written for general $m$. This completes
Theorem A for all $m\ge2$.

## 9. Theorem B: optimality of the speed

**Lemma R (regularity) [proved].**
- (a) For Lebesgue-a.e. $v\in H_L$: $v$ has no point with $v=0=\nabla v$, and $v$ is a Morse function. For each fixed $t\in\mathbb R$, a.e. $v$ has $-t$ as a regular
  value. Since the law of $f_L$ on $H_L$ has a density, these hold a.s. for $f_L$.
- (b) a.s. $f_L$ has finitely many critical points.
- (c) On the open set $O_t=\{v\in H_L:-t\text{ is a regular value of }v\}$, $v\mapsto N(v+t)$ is locally constant, hence Borel. In particular $N(f_L)$ and
  $N(f_L+t)$ are random variables.

*Proof.* (a) We use the transversality theorem (Guillemin–Pollack, *Differential Topology*, Ch. 2 §3): if $F:X\times S\to Y$ is smooth and transversal to
a submanifold $Z$, then $F(\cdot,s)\pitchfork Z$ for a.e. $s$.
- Take $X=\mathbb T^m$, $S=H_L$, $F(x,v)=(v(x),\nabla v(x))\in\mathbb R^{m+1}$ and $Z=\{0\}$. For fixed $x$, $v\mapsto F(x,v)$ is linear and onto: $v=1$ gives $(1,0)$ and
  $v=\sin(y_i-x_i)\in H_L$ gives $(0,e_i)$. So $F$ is a submersion, and for a.e. $v$, $F(\cdot,v)\pitchfork\{0\}$. Since $\dim X=m<m+1$, this means
  $F(\cdot,v)$ misses $0$.
- With $F(x,v)=\nabla v(x)$ and $Z=\{0\}$, the same argument gives: for a.e. $v$, $\nabla v\pitchfork\{0\}$, i.e. $\nabla^2v$ is invertible at every critical point.
- The set of $v$ for which $-t$ is a critical value is the translate by $-t\cdot\mathbf 1\in H_L$ of the null set of the first item.

(b) Nondegenerate critical points are isolated, and $\mathbb T^m$ is compact.

(c) $O_t$ is open by compactness. Let $v\in O_t$ and let $w$ be so close to $v$ in $C^1$ that $-t$ is a regular value of $v_\sigma=v+\sigma(w-v)$ for all
$\sigma$ in an open interval $I\supset[0,1]$; this is possible because $|v+t|+|\nabla v|$ has a positive minimum on $\mathbb T^m$, and on the
finite-dimensional space $H_L$ all norms are equivalent. Then $\mathcal M=\{(x,\sigma)\in\mathbb T^m\times I:v_\sigma(x)=-t\}$ is a smooth manifold, and
the projection $\mathcal M\to I$ is a submersion: at a point of $\mathcal M$, $\nabla v_\sigma(x)\ne0$, so one can solve $\nabla v_\sigma\cdot\dot x=-(w-v)(x)$ for a
tangent vector with $\dot\sigma=1$. It is proper, since $\mathbb T^m$ is compact. Its image is open and closed in $I$, so either all fibres are empty or
the projection is onto. In the latter case, Ehresmann's fibration theorem makes it a locally trivial fibration over the interval $I$, so
$Z(v+t)$ and $Z(w+t)$ are diffeomorphic. Either way $N(v+t)=N(w+t)$. $\square$

**Lemma Mo (components of a regular level) [proved].** Let $g\in C^\infty(\mathbb T^m)$ be Morse ($m\ge2$) and let $a$ be a regular value. Then the number of
components of $g^{-1}(a)$ is at most the number of critical points of $g$ with value $<a$.

*Proof.* $M_a=g^{-1}((-\infty,a])$ is a compact $m$-manifold with boundary $\partial M_a=g^{-1}(a)$. Use $\mathbb Z/2$ coefficients and $b_i=\dim H_i$.
1. The exact sequence $H_1(M_a,\partial M_a)\to H_0(\partial M_a)\to H_0(M_a)$ of the pair gives $b_0(\partial M_a)\le b_1(M_a,\partial M_a)+b_0(M_a)$.
2. Lefschetz duality (Hatcher, *Algebraic Topology*, Theorem 3.43; every manifold is $\mathbb Z/2$-orientable) and universal coefficients over a field
   give $b_1(M_a,\partial M_a)=\dim H^{m-1}(M_a)=b_{m-1}(M_a)$.
3. By Milnor, *Morse Theory*, Theorem 3.5 and its proof, $M_a$ has the homotopy type of a CW complex with one $\lambda$-cell for each critical point of
   index $\lambda$ in $M_a$, all with value $<a$, since $a$ is regular. So $b_\lambda(M_a)\le c_\lambda$, the number of such critical points.

Hence $b_0(\partial M_a)\le c_0+c_{m-1}$. As $0\ne m-1$, this is at most the number of critical points with value $<a$. $\square$

**Lemma KR (Kac–Rice upper bound) [proved].** For $L\ge1$ and $t\ge0$,
$$\mathbb E\,\#\{x\in\mathbb T^m:\nabla f_L(x)=0,\ f_L(x)<-t\}\le C_{KR}\,e^{-t^2/4}L^m,\qquad C_{KR}=(2\pi)^{m/2}\sigma_-^{-m}\,m!\,((2m-1)!!)^{1/2}.$$

*Proof.* Write $f=f_L$ and $n(z)=\#\{x:\nabla f(x)=z,\ f(x)<-t\}$. Let $\psi_\rho=|B(0,\rho)|^{-1}\mathbf 1_{B(0,\rho)}$.
1. *Area formula.* (Evans–Gariepy, Theorem 3.9, applied on a fundamental domain to the Lipschitz map $\nabla f$, with
   $g(x)=\mathbf 1\{f(x)<-t\}\psi_\rho(\nabla f(x))$):
   $$\int_{\mathbb R^m}\psi_\rho(z)n(z)dz=\int_{\mathbb T^m}\mathbf 1\{f<-t\}\psi_\rho(\nabla f)|\det\nabla^2f|\,dx .$$
2. *Lower semicontinuity at $z=0$.* On the a.s. event of Lemma R(a),(b), each of the finitely many critical points $x$ with $f(x)<-t$ has a neighbourhood
   mapped diffeomorphically by $\nabla f$ onto a neighbourhood of $0$, on which $f<-t$; these neighbourhoods are disjoint. So $n(z)\ge n(0)$ for small
   $|z|$, and $n(0)\le\liminf_{\rho\to0}\int\psi_\rho n$.
3. *Expectation.* By Fatou's lemma, Tonelli's theorem and stationarity,
   $$\mathbb En(0)\le\liminf_{\rho\to0}(2\pi)^m\,\mathbb E\bigl[\mathbf 1\{f(0)<-t\}\psi_\rho(\nabla f(0))|\det\nabla^2f(0)|\bigr].$$
   Here $\nabla f(0)=D^{-1/2}\sum\sqrt2\eta_kk$ depends only on the $\eta_k$, and $(f(0),\nabla^2f(0))$ only on $(\xi_0,\xi_k)$, so they are independent. Hence the
   expectation factorizes, and $\mathbb E\psi_\rho(\nabla f(0))\to p_{\nabla f(0)}(0)=(2\pi)^{-m/2}(L\sigma_L)^{-m}$ by (E3).
4. *The determinant.* By Cauchy–Schwarz,
   $$\mathbb E[\mathbf 1\{f(0)<-t\}|\det\nabla^2f(0)|]\le\mathbb P\{f(0)<-t\}^{1/2}(\mathbb E\det(\nabla^2f(0))^2)^{1/2}\le e^{-t^2/4}\,m!\,((2m-1)!!)^{1/2}L^{2m}.$$
   This uses Minkowski over the $m!$ terms of the determinant, generalized Hölder,
   $\mathbb E\prod_{i=1}^mY_i^2\le\prod_i(\mathbb EY_i^{2m})^{1/m}=(2m-1)!!\prod_i\operatorname{Var}Y_i$, and $\operatorname{Var}\partial_i\partial_jf(0)=D^{-1}\sum k_i^2k_j^2\le L^4$.

Multiplying, and using $\sigma_L\ge\sigma_-$, gives the claim. $\square$

**Lemma CM (Cameron–Martin, squared form) [proved].** If $\xi$ is standard Gaussian in $\mathbb R^D$, $h\in\mathbb R^D$ and $A$ is Borel, then
$\mathbb P\{\xi\in A\}\ge\mathbb P\{\xi+h\in A\}^2e^{-|h|^2}$.

*Proof.* Let $E=\{y:y+h\in A\}$ and let $\gamma$ be the law of $\xi$. Shifting, $\gamma(A)=\int_Ee^{-\langle h,y\rangle-|h|^2/2}d\gamma(y)$. By Cauchy–Schwarz,
$$\gamma(E)^2\le\int_Ee^{-\langle h,y\rangle-|h|^2/2}d\gamma\cdot\int e^{\langle h,y\rangle+|h|^2/2}d\gamma=\gamma(A)e^{|h|^2}.\qquad\square$$

*Proof of Theorem B.* Let $\varepsilon'>0$ and $t_0=2\bigl(\log_+\frac{2C_{KR}}{\varepsilon'(2\pi)^m}\bigr)^{1/2}$.
1. A.s. $f_L$ is Morse and $-t_0$ is a regular value (Lemma R). So by Lemma Mo, $N(f_L+t_0)$, the number of components of $f_L^{-1}(-t_0)$, is at most
   the number of critical points of $f_L$ with value $<-t_0$.
2. By Lemma KR and Markov's inequality,
   $$\mathbb P\{N(f_L+t_0)>\varepsilon'V_L\}\le\frac{C_{KR}e^{-t_0^2/4}}{\varepsilon'(2\pi)^m}\le\frac12 .$$
3. The constant function $t_0$ equals $f_L$'s coefficient shift $\xi_0\mapsto\xi_0+t_0\sqrt D$, i.e. $h=t_0\sqrt De_0$ with $|h|^2=t_0^2D$. This confirms the
   planner's $\lVert t\mathbf 1\rVert^2_{H_L}=t^2D$. Writing $f_L(\xi)$ for the polynomial with coefficient vector $\xi$, let
   $A=\{\xi\in\mathbb R^D:f_L(\xi)\in O_0,\ N(f_L(\xi))\le\varepsilon'V_L\}$, which is Borel by Lemma R(c). Then
   $\{\xi+h\in A\}$ equals $\{N(f_L+t_0)\le\varepsilon'V_L\}$ up to a null set, so it has probability $\ge\frac12$.
4. Lemma CM gives
   $$\mathbb P\{N(f_L)\le\varepsilon'V_L\}\ge\tfrac14e^{-t_0^2D}\ge\tfrac14e^{-t_0^23^mL^m}\ge e^{-C'L^m},\qquad C'=3^mt_0^2+\log4 .\qquad\blacksquare$$

*Remark.* The naive form of the shift, which requires $\sup|f_L|<t$ so that $f_L+t>0$, fails at fixed $t$: $\sup_{\mathbb T^m}|f_L|$ is of order
$\sqrt{2m\log L}$, so $f_L+t>0$ forces $t\gtrsim\sqrt{\log L}$ and costs $e^{-cL^m\log L}$. The Kac–Rice count avoids this. The number of components of
$\{f_L=-t\}$ is not $0$ with high probability, but it is $O(e^{-t^2/4}L^m)$ in mean, uniformly in $L$.

## 10. Risks, and what is transplanted versus new

*The cube's limit measure is not rotation invariant.* Nothing uses isotropy.
- NS16 Theorem 1 needs only ($\rho1$)–($\rho4$), checked in (F1), and holds for every bounded open convex $S\ni0$; we use the axis-parallel cube
  $S=\Lambda^\circ(0,1)$.
- NS16 Lemma 6 needs only normalization, $C^{2,2}$ bounds and a nondegenerate gradient (F2).
- NS16's tameness (Definitions 4–6: controllability, translation-invariant local limits, no atoms) has no isotropy condition, and NS16 §2.1 treats
  exactly the cube.
- Our covariance bounds (Lemma G) and Lemma C are coordinate-wise. Lemma KR uses only $\operatorname{Cov}\nabla f_L(0)=L^2\sigma_L^2I$, which holds by
  the hyperoctahedral symmetry of $\Lambda_L$ (E3); a lower bound on the smallest eigenvalue would suffice.

*Uniformity in $L$ of the stable fraction.* The mean of the truncated tile count is bounded below uniformly in $L$ (Proposition T) by three inputs:
- the count of $f_L$ itself in a tile, through the explicit coupling of Lemma C and lower semicontinuity with Fatou (Lemma M);
- the near-critical points, through the same coupling and NS16 Lemma 6 for $F_\Lambda$ (Lemma U);
- the two remainders, $G_r$ (Lemma G, uniform in $L\ge1$) and $\tilde r$ (Lemma S(d): all variances $\le e_r\le2m\eta$).

The Borell–TIS step needs a row-sum variance proxy that is uniform in $L$, and this is Lemma G(c). The covariance of $\tilde r$ is a Dirichlet-type kernel
of the boundary shell, and its row sums are not bounded uniformly in $L$. This is why $r$ is handled by Lemma PP and Lemma X instead.

*Dependence on the all-$m$ machinery for $m\ge3$.* Only T1, T2, T4 and T6 depend on $m$; their $m\ge3$ versions are K 9.1, 9.2, 9.3 and 9.5, verified
in `targets/kostlan-lower-tail/AUDIT.md`. `targets/rm-lower-tail/` is not used.

*Transplanted unchanged:* T1–T7 (stability, counting, chart invariance, Morrey, Hoeffding, Borell–TIS bad-cell count, smooth versions), and the
order of the deterministic and probabilistic steps of P Theorem 1.1 / K §12.

*New:*
- the spectral split with a smooth multiplier and an exact coupling (Lemma S);
- the periodization identity, which turns the smooth part into a white-noise convolution on $\mathbb T_L$ with a Schwartz kernel independent of $L$
  (Lemma P);
- uniform-in-$L$ remainder bounds for the periodized kernel (Lemma G);
- the Plancherel–Pólya treatment of the boundary shell (Lemmas PP, X);
- the coupling and the means (Lemma C, Proposition T);
- Theorem B (Lemmas R, Mo, KR, CM).

The Plancherel–Pólya–Bernstein mechanism (sums of samples of a band-limited function bounded by its $L^2$ norm) also appears in the one-variable
work of Nguyen–Zeitouni (large sieve and Bernstein inequalities, NZ24 §2); its use here to count bad tiles is new as far as we can tell.

## 11. Literature

*Searches.* All run on Mon Dec 21 2026 and completed before 06:03 AM PST; third-party sources were kept in `/tmp/trig_lit` only.

arXiv API queries, sorted by submission date, entries since 2019 inspected:
- `abs:"trigonometric" AND abs:"nodal"`; `abs:"trigonometric polynomials" AND abs:"concentration"`
- `abs:"nodal components" AND abs:"concentration"`; `abs:"nodal domains" AND abs:"concentration"`
- `abs:"connected components" AND abs:"zero set" AND abs:"concentration"`
- `abs:"band-limited" AND abs:"nodal"` (also with "band limited")
- `abs:"lower tail" AND abs:"nodal"`; `abs:"lower concentration" AND abs:"Gaussian"`
- `abs:"Nazarov-Sodin" AND abs:"torus"`; `abs:"random trigonometric" AND abs:"several variables"`
- `abs:"nodal" AND abs:"torus" AND abs:"Gaussian"`; `abs:"large deviations" AND abs:"nodal"`; `abs:"number of nodal" AND abs:"deviation"`
- `abs:"random trigonometric polynomials" AND abs:"zero set"`; `abs:"trigonometric" AND abs:"connected components"`
- `abs:"Nazarov" AND abs:"Sodin" AND abs:"concentration"`; `abs:"exponential concentration" AND abs:"Gaussian"`
- `abs:"number of connected components" AND abs:"Gaussian" AND abs:"tail"`; `abs:"topological" AND abs:"concentration" AND abs:"Gaussian field"`
- `abs:"nodal set" AND abs:"concentration"`; `abs:"excursion sets" AND abs:"concentration"`; `abs:"nodal domains" AND abs:"Gaussian" AND abs:"tail"`
- `ti:"nodal" AND ti:"concentration"`; `abs:"Kostlan" AND abs:"lower tail"`; `abs:"components" AND abs:"lower tail" AND abs:"Gaussian"`

Web searches:
- "exponential concentration number of nodal components random trigonometric polynomials several variables torus 2025 2026"
- "lower concentration nodal domains Nazarov-Sodin constant band-limited Gaussian functions flat torus exponential bound"
- "trigonometric polynomials nodal lower tail OR large deviations number of components Gaussian 2024 2025 2026 arXiv"
- "random Fourier series flat torus number of nodal domains concentration trigonometric Gaussian several variables OR multivariate Nazarov Sodin
  constant 2026"

*Sources read.*
- **NS16** (arXiv:1507.02017, source).
  - §1.6.3: "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small
    components, which do not exist when $f_L$ is an eigenfunction of the Laplacian." The ensembles considered include the trigonometric ensemble of
    §2.1, which is our cube case.
  - §1.5.2: even the variance is open.
  - The ball cutoff does not appear in NS16. The list of further examples in §2 points to Canzani–Sarnak, Kurlberg–Wigman, Rozenshein and
    Sarnak–Wigman.
- **Sarnak–Wigman** (arXiv:1510.08500): band-limited functions on $(\mathbb S^n,g)$; laws of topologies; the law of large numbers only. Not the torus,
  no tails.
- **Nguyen–Zeitouni** (NZ24, arXiv:1912.12051): exponential concentration (both tails) for the number of real roots of one-variable trigonometric
  polynomials. One variable only.
- **Aguirre–Nguyen–Wang** (ANW25, arXiv:2402.08773): one-variable roots only; surveys NS09 and Rozenshein for $m\ge2$.
- **Rivera–Vanneuville** (RV19, arXiv:1711.05009): lower concentration for planar stationary fields via quasi-independence; no torus ensembles.
- **Beliaev–Muirhead–Rivera** (BMR20, arXiv:1811.08169): lower concentration for stationary fields on $\mathbb R^d$ (§1) and for Kostlan's ensemble
  (Cor. 2.18 of v3); trigonometric ensembles are not treated. A mixing route would pay decorrelation errors that the slowly decaying Dirichlet-type
  kernels make large.
- **Lakshmi Priya** (Pri26, arXiv:2012.10302): concentration for Laplace eigenfunction ensembles: monochromatic waves, arithmetic random waves on
  $\mathbb T^2$, spherical harmonics.
- **Rozenshein** (arXiv:1604.00638): arithmetic random waves on $\mathbb T^d$, i.e. eigenfunctions, not the trigonometric ensemble.
- **Nazarov–Sodin 2020** (NS20, arXiv:2006.07730): variance lower bound on $\mathbb S^2$ (§13: spherical harmonics); no concentration.
- **McAuley** (McA26, arXiv:2601.04002): concentration bounds for non-local functionals of stationary fields on $\mathbb R^d$; its introduction records
  only the weaker lower bounds of RV19 and BMR20 for general fields, and nothing on torus ensembles.
- **2024–2026 hits**, none on component counts of multivariate trigonometric ensembles:
  - arXiv:2611.33436 (Nov. 2026): quantitative convergence of the *nodal length* of 2D random trigonometric polynomials;
  - arXiv:2612.30202 (Dec. 2026): roots of 1D trigonometric polynomials with heavy tails;
  - arXiv:2610.37113 (Oct. 2026): CLTs for Fourier functionals, including band-limited fields on $\mathbb T^d$, which are local functionals;
  - arXiv:2607.19192 (Paley–Wiener concentration; unrelated), arXiv:2609.01007 (1D zeros), arXiv:2501.10226 (cumulants of zeros and critical
    points; LLN and CLT).

**Verdict: Theorem A is NEW AS FAR AS WE CAN TELL**, for both cutoffs and every $m\ge2$. No exponential, stretched-exponential or polynomial lower-tail
bound for $N(f_L)$ was found. NS16 §1.6.3 states that the authors could not prove concentration for these ensembles, and the N095 sheet lists "both
tails for the trigonometric ensemble on the torus" as open. Theorem B is elementary (Cameron–Martin, Morse theory, a Kac–Rice upper bound); we found
no reference and claim no novelty for it beyond the observation.

## 12. Proposed text for the N095 sheet (item (11))

To be inserted after item (10) of "Our progress", with matching additions to "Proof in brief", "Credit", "Still open" and the audit record. The
labels are those of the sheet's bibliography.

```latex
\item[(11)] \emph{The lower tail for the trigonometric ensemble on the torus.} Let $m\ge2$, let $B$ be the cube $[-1,1]^m$ or the closed
unit ball of $\R^m$, $\Lambda_L=\Z^m\cap LB$, $D=\#\Lambda_L$, and let
$f_L(x)=D^{-1/2}\bigl(\xi_0+\sum_{k\in\Lambda_L^+}\sqrt2(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)\bigr)$ on $\mathbb T^m=\R^m/2\pi\Z^m$ with i.i.d.\
$N(0,1)$ coefficients ($\Lambda_L^+$ contains one of $\pm k$ for each $k\in\Lambda_L\setminus\{0\}$). Let $\nu_B$ be the Nazarov--Sodin
constant of the stationary field on $\R^m$ with covariance $|B|^{-1}\int_Be^{i\lambda\cdot x}d\lambda$; then $\nu_B>0$ and
$\E N(f_L)=(\nu_B+o(1))(2\pi L)^m$ \cite[Theorem~1 with Appendix~C.2; Theorem~3 with \S2.1 for the cube]{NS16} (for the ball, the
hypotheses of \cite[Theorem~3]{NS16} are checked in the same way). For every $\varepsilon>0$ there are $c,C>0$, depending only on $m$,
$B$ and $\varepsilon$, with
\[
\P\{N(f_L)<(\nu_B-\varepsilon)(2\pi L)^m\}\le Ce^{-cL^m}\qquad(L\ge1).
\]
The speed is optimal: for every $\varepsilon'>0$ there is $C'$ with $\P\{N(f_L)\le\varepsilon'(2\pi L)^m\}\ge e^{-C'L^m}$ for all $L\ge1$.
```

*Proof in brief (11)* (to append to the sheet's "Proof in brief"):

```latex
(11): a smooth spectral cut-off $\chi$ ($\chi=1$ on $(1-\eta)B$, supported in $B$) splits $f_L=f_\chi+r$ into independent parts, and by
Poisson summation $f_\chi(\cdot/L)$ is, up to a factor bounded above and below, the white-noise convolution $q^{\rm per}*W$ on the torus
$\R^m/2\pi L\Z^m$, where $q$ is the inverse Fourier transform of $\chi$ and does not depend on $L$. The proof of (1) (in dimension $m$, with
the tools of (8)) runs for $q^{\rm per}*W$: the covariance bounds for the periodized remainder, and hence the Borell--TIS step, are uniform in
$L$. The boundary-shell remainder $r$, whose covariance has unbounded row sums, is handled by a Plancherel--P\'olya inequality: the sum over
unit cubes of $\sup|r(\cdot/L)|^2$ is at most $4^m(2\pi L)^m\|r\|_2^2$, and $\|r\|_2^2$ is a weighted chi-square with mean $O(\eta)$, so $r$ is
small on all but a small fraction of the tiles outside an event of probability $e^{-cD}$. The means of the truncated tile counts are bounded
below uniformly in $L$ by an explicit spectral white-noise coupling of $f_L(\cdot/L)$ with the limit field. Optimality: shifting the constant
coefficient by $t\sqrt D$ costs $e^{-t^2D}$ (Cameron--Martin), and by Morse theory the number of components of $\{f_L=-t\}$ is at most the
number of critical points below $-t$, whose mean is $O(e^{-t^2/4}L^m)$ by a Kac--Rice bound, uniformly in $L$.
```

*Credit (11)* (to append to the sheet's "Credit"):

```latex
(11) is new as far as we can tell: \cite[\S1.6.3]{NS16} state that exponential concentration could not be proved for the non-eigenfunction
ensembles there, which include the trigonometric ensemble, and no lower-tail bound at any speed was found; for $m=1$ the number of roots
concentrates exponentially \cite{NZ24}, and the one-variable proof there also uses Bernstein and large-sieve inequalities. The scheme is that
of (1) and (8); new are the periodization identity, the Plancherel--P\'olya control of the boundary shell, and the coupling for the means.
The optimality statement is elementary.
```

*Still open:* replace "both tails for the trigonometric ensemble on the torus" by "the upper tail for the trigonometric ensemble on the torus".
*Audit record:* add "item (11): `targets/trig-lower-tail/AUDIT.md`" once the audit exists.
