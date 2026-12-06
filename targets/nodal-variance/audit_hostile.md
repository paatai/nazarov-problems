# nodal-variance — Hostile audit of `constructor_A.md` (with literature duty)

Project author: Paata Ivanisvili. Role: hostile auditor (first audit). Date: 2026-12-06.

**Version audited.** `constructor_A.md`: 677 lines, sha256 `b9740b86d2357d0b6bf8229a25b84214cbf349e91b406f63c8c857c5cf34022e`,
commit `4b672b5`, together with `code_A/`. `NOTE.md`: sha256 `23b4cedf…2b2568`. The blind-reconstruction file in this folder was not
opened. All my scratch code lives in `/tmp` and nothing else in the repository was written.

---

## Verdict

**Mathematics: VALID WITH FIXES.** I found no fatal error. I checked Theorem A(i)–(iii), Theorem B and Proposition C line by
line: every inequality, both integrations by parts, every limit interchange, every constant, and the hypotheses of every cited
theorem. I also ran independent numerics (§6). The four required fixes (Fix 1–Fix 4) are minor and fully specified below. None of them
changes a proof step, a constant or an exponent. Labels F1–F6 in this file always mean the constructor's standing facts of its §1.

**Novelty verdict.**

| Claim | Verdict |
|---|---|
| A(i)–(ii): $\operatorname{Var}N(f_n)\le Cn^{7/2}$ for all $n$, and $\limsup n^{-7/2}\operatorname{Var}N(f_n)\le 1/(\pi\sqrt2)$ | **NEW AS FAR AS WE CAN TELL** (searches in §2.4). Methodologically it is a direct spherical adaptation of the planar $R^{7/2}$ bound of Beliaev–McAuley–Muirhead (BMM 2025). |
| A(iii) and the explicit non-degeneracy estimates of §6 | NEW AS FAR AS WE CAN TELL; routine. |
| Theorem B (BV structure and pivotal identity) | **Not new in substance.** It is Gaussian (Ornstein–Uhlenbeck) interpolation, and the pivotal form is the spherical analogue of BMM's variance formula. The finite-dimensional BV derivation is a clean alternative route, not a new result. |
| Prop. C (odd chaoses and the second chaos vanish) | **KNOWN.** Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076 (Dec 2025), Cor. `c:ofmain1` (Theorem `thm:Main1` with $M=1$). The odd chaoses are immediate from $N(-\xi)=N(\xi)$. |
| Task (i): previous best bound | $\operatorname{Var}N(f_n)\lesssim n^{4-2/15}$ (NS 2020, deduced from the $\varepsilon^{15}$ concentration of NS 2009). I found no spherical $n^{7/2}$ anywhere, so $7/2<58/15\approx3.867$ is a genuine improvement. |

### Required fixes (all minor)

- **Fix 1 (misquoted theorem, constructor §9.1, also `NOTE.md` §3).** BMM's variance upper bound (arXiv:2303.07823, Thm `t:vub`;
  Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025) 713–745) reads
  $\operatorname{Var}[N_\star(R)]\le cR^d\int_{\Lambda_{2R}}\widetilde K(x)\,dx$ with
  $\widetilde K(x)=\sup_{y:|y-x|\le1}|K(y)|$ (TeX line 429). The expression $\max_{|\alpha|\le2}|\partial^\alpha K|$ is not their
  integrand: it comes from their decay hypothesis (Assumption 1(2): $\max_{|\alpha|\le2}\partial^\alpha K(x)\to0$). Replace
  "$\int_{\Lambda_{2R}}\max_{|\alpha|\le2}|\partial^\alpha K|$" by "$\int_{\Lambda_{2R}}\widetilde K$, $\widetilde K(x)=\sup_{|y-x|\le1}|K(y)|$".
  No proof in the file uses this statement.
- **Fix 2 (Prop. C is known; constructor §0 item 4, the statement of Prop. C, §8).** Replace "This is elementary and likely folklore" by:
  "Known. For any square-integrable functional of the standard Gaussian vector of an irreducible real representation that is invariant and
  0-homogeneous, the first and second chaos vanish [GMPPS, arXiv:2512.17076, Cor. `c:ofmain1`]. Betti numbers of level sets of
  (uniform) random spherical harmonics are listed explicitly in their Cor. `c:splendid1`(v). All odd chaoses vanish because
  $N(-\xi)=N(\xi)$. The short proof is included for completeness." Also, Schur's lemma only needs irreducibility over $\mathbb R$: a
  symmetric matrix commuting with an irreducible real representation has invariant eigenspaces, hence is scalar. "Absolutely
  irreducible" is harmless but unnecessary.
- **Fix 3 (the constant in A(i) is ineffective; Theorem A(i), §0, §7).** Add after "absolute constant $C$": "absolute but
  **non-effective**: $C$ depends on $n_0=n_1(40)$ of Prop. 6.9, which comes from the Mehler–Heine compactness argument (Lemma 6.8)
  and from the unquantified $\min_{[\rho_1,40]}s_\infty>0$ (Lemma 6.7)." The $\limsup$ constant in (ii) is explicit; only the
  threshold beyond which it applies is non-effective.
- **Fix 4 (overstated difference from BMM; constructor §0 item 1).** Replace "The proof is not a transcription of theirs. We use neither
  the topological-event covariance formula nor stationarity." by: "The bounding step is that of BMM's proof of Thm `t:vub` (via
  their Cor. `c:vf`): termwise $|J(\xi)J(\eta)K|\le4|K|$, then the two-point Kac–Rice density integrated in $t$. What differs is how
  the identity is derived. Finite-dimensional BV calculus replaces the BMR covariance formula, so stationarity is not needed. The
  sphere-specific inputs are the antipodal pairing and the uniform non-degeneracy of §6."

Recommended but optional:

- (R1) Lemma 3.5 can be sharpened to $J\in\{-2,0,2\}$. Fix a state of the second saddle. The arcs outside the first disc pair its four
  boundary points without crossings, because the complement of a disc in $\mathbb S^2$ is a disc. Each local resolution therefore changes
  the cycle count by exactly $\pm1$, and the two saddles contribute $\pm1\pm1$. The Monte Carlo in §6 shows only even jumps.
- (R2) State the semigroup form of Theorem B (§3.1 below), since that is the form in which the identity is usually quoted.
- (R3) In Theorem A(iii), add that for $3\le n<n_0$ the value $V(n)$ is a rigorous bound only conditionally on (ND$_n$), and that (ND$_n$)
  is [numerical] there. The statement as written ("for every $n\ge3$ for which (ND$_n$) holds") is already correct.

---

## 1. What is claimed (version above)

Notation follows the constructor. $D=2n+1$, $\nu=\sqrt{n(n+1)}$, and $f_\xi=\langle\xi,Y\rangle$ on $\mathbb S^2(\nu)$ with
$\sum_iY_i(x)Y_i(y)=K(x,y)=P_n(\cos(d(x,y)/\nu))$, $X\sim N(0,I_D)$. $N(\xi)$ is the number of nodal components (nodal domains
minus one, so the variance is the same).

- **A(i)** $\operatorname{Var}N(f_n)\le Cn^{7/2}$ for all $n\ge1$. **A(ii)** $\limsup n^{-7/2}\operatorname{Var}N(f_n)\le1/(\pi\sqrt2)\approx0.2251$.
  **A(iii)** For every $n\ge3$ satisfying (ND$_n$),
  $\operatorname{Var}N\le V(n)=\frac{2^{5/3}}{8\pi}\nu^4\int_0^\pi|P_n(\cos\theta)|\,s_n(\nu\theta)^{-1/6}\sin\theta\,d\theta$.
- **(ND$_n$)** $s_n(\rho)=\det\big(A-B^TA^{-1}B\big)>0$ on $(0,\pi\nu)$. It is proved for $n\ge n_0$ (Prop. 6.9, non-explicit) and
  checked numerically for tested $3\le n\le800$.
- **Theorem B.** Under (ND$_n$): $H^{D-1}(\Delta_{sing})=0$, $N\in BV_{loc}$ with $DN=J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$, $|J|\le2$, and the pivotal identity (§3).
- **Prop. C.** $\Pi_kN=0$ for odd $k$ and for $k=2$.

---

## 2. Literature (task (i))

### 2.1 The current best upper bound

- **NS 2020** (P127, `variance-final-June2020.tex` lines 169–176): "$n^\sigma\lesssim\operatorname{Var}[N(f_n)]\lesssim n^{4-\sigma}$
  with some $\sigma>0$. The upper bound with $\sigma=\frac2{15}$ follows from the exponential concentration of $N(f_n)$ around its
  mean (see [NS1, Remark 1.2])". Here NS1 is NS 2009, Amer. J. Math. 131.
- **NS 2009** (P040, `main.tex` lines 148–157, remark "Sharpness of Theorem 1.1"): the proof "gives a very small value
  $c(\epsilon)\gtrsim\epsilon^{15}$".
- **Derivation.** By Courant, $0\le N/n^2\le1$ and $a\le1$, so
  $$\operatorname{Var}N\le\mathbb E(N-an^2)^2=n^4\int_0^12\varepsilon\,\mathbb P(|N/n^2-a|>\varepsilon)\,d\varepsilon\le n^4\int_0^\infty2\varepsilon\min\{1,Ce^{-c\varepsilon^{15}n}\}\,d\varepsilon=C'n^{4-2/15}.$$
  This holds when the prefactor $C$ is independent of $\varepsilon$, which is how the authors write the bound in their 2020 workshop slides
  ("$\mathbb P[|N-\nu n^2|>\varepsilon n^2]<Ce^{-c\varepsilon^{15}n}$ yields $\operatorname{Var}[N(f_n)]\lesssim n^{4-2/15}$"). With
  only $C(\varepsilon)\le\varepsilon^{-O(1)}$ one would lose at most a factor $(\log n)^{2/15}$.
- **Same bound elsewhere.** BMM 2022 (Probab. Math. Phys. 3 (2022), doi 10.2140/pmp.2022.3.105, arXiv:1908.10708) quotes
  "$\operatorname{Var}(N_{LS}(D_R,0))<cR^{4-2/15}$ in the case of random spherical harmonics".
- **Nothing better found for $\mathbb S^2$.** Priya (arXiv:2012.10302) proved $\varepsilon^{16}$ concentration, which gives $R^{4-1/8}$
  for the random plane wave (RPW). On the sphere it covers geodesic balls of radius $\le\delta n$ (her Thm 1.9), and the resulting exponent is
  worse than $2/15$.
- **Answer to (i).** The best published bound is $\operatorname{Var}N(f_n)\lesssim n^{4-2/15}=n^{3.8\overline6}$, so the claimed $n^{7/2}$ improves it.

### 2.2 Is $n^{7/2}$ on $\mathbb S^2$ already known? (No.)

- **Attribution correction.** The task text attributes "A covariance formula for topological events of smooth Gaussian fields"
  (Ann. Probab. 48(6) (2020) 2845–2893) to Beliaev–McAuley–Muirhead. The authors are **Beliaev–Muirhead–Rivera** (BMR),
  arXiv:1811.08169; the constructor cites it correctly.
- **BMR.** The formula is proved on manifolds for stratified sets. The applications are strong mixing and lower concentration, including the Kostlan ensemble
  on $\mathbb S^d$. Their strong-mixing corollary is stated for sets in an open hemisphere because of the antipodal degeneracy. There is no
  variance bound for spherical harmonics.
- **BMM 2022 (PMP).** Planar lower bounds only ($R^2$ generically, $R^3$ for the RPW at non-zero levels).
- **BMM 2025** (arXiv:2303.07823). Planar and stationary. Thm `t:vub` gives $R^{7/2}$ for the RPW, improving Priya's
  $R^{4-1/8}$ (TeX line 457). The sphere appears only through NS 2020 (TeX line 311).
- **BMM CLT** (arXiv:2205.09085, Ann. Probab. 2024). Euclidean, integrable correlations.
- **McAuley** (arXiv:2601.04002, Jan 2026), TeX line 574: "the covariance formula in [bmr20] was actually proven on general
  manifolds, which **may offer a route** to establishing limit theorems for ensembles of Gaussian fields on manifolds". So the
  manifold extension is listed as open in this line of work.
- **Muirhead–Rivera–Vanneuville–Köhler-Schindler** (arXiv:2010.11770) and **Rivera–Vanneuville** (arXiv:1711.05009, 1711.05012). Percolation and
  quasi-independence; no variance bounds.
- **Muirhead–Wigman** (arXiv:2406.09659). Giant component of spherical ensembles; no variance of the nodal count.
- **Beliaev's survey** "Smooth Gaussian fields and percolation" (Probab. Surveys 2023, arXiv:2207.13448). It lists the NS lower bound and the BMM
  lower bounds, and its open-problem list asks for $R^2$ growth of the nodal-domain variance. No spherical upper bound better than
  $n^{4-2/15}$.
- **GMPPS** (arXiv:2512.17076). Chaos cancellations (see §2.3); no upper bound on $\operatorname{Var}N$.
- **Conclusion.** I found no statement of an $O(n^{7/2})$ (or any $o(n^{4-2/15})$) bound for spherical harmonics. Verdict: **NEW
  AS FAR AS WE CAN TELL**. Caveat for the write-up: an expert would view it as the expected outcome of BMM's method transplanted to
  $\mathbb S^2$, so the novelty is incremental. Its value lies in a complete proof that handles the antipodal degeneracy and gives uniform-in-$n$
  non-degeneracy.

### 2.3 Proposition C is known

GMPPS Cor. `c:ofmain1` reads: let $G$ be a compact group and $L:G\to SO(N)$ an irreducible real representation. Let $\gamma\sim N(0,I_N)$,
and let $E$ satisfy $E(\gamma)\in L^2$, $E(R^*\gamma)=E(\gamma)$ and $E(t\gamma)=E(\gamma)$. Then $E(\gamma)[1]=E(\gamma)[2]=0$.
Their stated quantifier "for all $t\in\mathbb R$" must exclude $t=0$, and the a.s. version suffices. With $G=SO(3)$, $L=\varrho$ on $\mathcal H_n$ and $E=N$ (invariant by F5, even and
0-homogeneous by F6), this is exactly the $k=1,2$ part of Prop. C. The constructor's proof (Schur's lemma plus the trace computation using
independence of $|X|$ and $X/|X|$) is correct. Hence the KNOWN verdict and Fix 2.

### 2.4 Search log (2026-12-06)

**arXiv API** (`export.arxiv.org`, sorted by date; total hits in brackets):

| Query | Hits |
|---|---|
| `all:"nodal domains" AND all:variance` | 2 |
| `all:"nodal components" AND all:variance` | 2 |
| `all:"excursion set components"` | 2 |
| `au:McAuley_M` | 0 |
| `au:Muirhead_S` | 81 (astronomy homonym) |
| `au:Beliaev_D` | 5 |
| `all:"random spherical harmonics" AND all:components` | 8 |
| `all:"spherical harmonics" AND all:excursion` | 12 |
| `all:"Bogomolny" AND all:"Schmit"` | 44 |
| `all:"nodal domains" AND all:fluctuations` | 4 |
| `all:"covariance formula" AND all:Gaussian` | 13 |
| `au:Muirhead AND all:Gaussian` | 30 |
| `au:McAuley AND all:Gaussian` | 13 |
| `au:Beliaev AND all:Gaussian` | 17 |
| `au:Vanneuville AND all:Gaussian` | 6 |
| `all:"level set components"` | 3 |
| `all:"number of connected components" AND all:"spherical harmonics"` | 3 |

None of these hits contains a spherical variance upper bound below $n^{4-2/15}$. The relevant hits are the works listed in §2.1–2.3. One more
lookup by id (arXiv:2511.02784, nodal counts of random-matrix eigenvectors) was irrelevant.

**OpenAlex citing works** (`filter=cites:<Wid>`, all titles inspected):

| Cited work | Id | Citing works |
|---|---|---|
| NS 2020 | W3034997319 | 14 |
| BMM 2025 | W4407379190 | 5 |
| BMR 2020 | W2900881716 | 23 |

The citers are McAuley 2026 (two papers), McAuley–Muirhead, BMM 2022/2024, Sartori, Sartori–Wigman, Gayet, Beliaev's survey, Alon et al.
(graphs and matrices), Peccati–Stecconi, Maini, the percolation papers, and others. None of them bounds the variance of the nodal count
on the sphere.

**General web search**, 4 queries, verbatim:

1. "variance number of nodal domains random spherical harmonics upper bound n^{7/2}"
2. "Beliaev McAuley Muirhead covariance formula number of excursion set components extension sphere spherical harmonics variance"
3. "Nazarov Sodin fluctuations number of nodal domains variance n^{4-2/15} improvement 2025 2026"
4. "pivotal measure Kac-Rice variance nodal component count Gaussian Laplace eigenfunctions sphere upper bound"

They returned the NS 2020 slides (source of the uniform-$C$ form in §2.1), BMM 2022/2025, Priya, the NS 2010 ICM survey and older
nodal-length papers. Nothing spherical at $n^{7/2}$. The engine's own summaries contained false statements ("$58/15<7/2$", and
"concentration implies $\operatorname{Var}=O(n^2)$"); they were discarded, and only primary texts were used.

**Sources read in full or in the relevant parts:** P127 (NS 2020), P040 (NS 2009), P100 (NS 2016); the TeX of BMM 2025 and of BMM CLT (in
`code_A/src/`); the TeX of BMR (1811.08169), GMPPS (2512.17076), McAuley (2601.04002) and Beliaev's survey (2207.13448); the
openness log `catalog/openness/C2_nodal.md`.

---

## 3. The BV / heat-flow identity (task (ii), first part)

### 3.1 Exact formula

Let $X^t=tX+\sqrt{1-t^2}\,\tilde X$, $\Phi(t)=\mathbb E[N(X)N(X^t)]=\sum_kt^k\|\Pi_kN\|^2$, and let $\gamma_t$ be the density of $(X,X^t)$.
Theorem B states
$$\operatorname{Var}N=\int_0^1\Phi'(t)\,dt,\qquad \Phi'(t)=\iint_{\Delta_{reg}^2}J(\xi)J(\eta)\,K\big(p(\xi),p(\eta)\big)\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta).$$
Substitute $t=e^{-s}$. Then $(X,X^{e^{-s}})$ is the Ornstein–Uhlenbeck coupling at time $s$, i.e.
$\mathbb E[g(X^{e^{-s}})\mid X]=(P_sg)(X)$:
$$\operatorname{Var}N=\int_0^\infty e^{-s}\,\Phi'(e^{-s})\,ds=\int_0^\infty e^{-s}\,\mathbb E\langle DN,P_sDN\rangle\,ds .$$
For $N\in C^1$, $\mathbb E\langle\nabla N,P_s\nabla N\rangle=\mathbb E\langle\nabla N(X),\nabla N(X^{e^{-s}})\rangle$. For the BV function
$N$, the inner bracket is defined by the double surface integral above, with $DN=J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$. So the formula
$\operatorname{Var}N=\int_0^\infty e^{-t}\mathbb E\langle\nabla N,P_t\nabla N\rangle dt$ asked about in the task **is valid in the
BV sense, and is exactly Theorem B**.

### 3.2 Validity in the distributional (BV) sense: checked

1. **Lemma 3.1** ($\Delta$ closed and Lebesgue-null; $\Delta_{reg}$ a smooth hypersurface with unit normal $\mathbf v=Y(p(\xi))=\nabla c$).
   Correct. $\nabla_\xi c=Y(p)+Dp^T\nabla f_\xi(p)=Y(p)$, and $|Y(p)|^2=K(p,p)=1$.
2. **Lemma 3.4** ($H^{D-1}(\Delta_{sing})=0$). Correct. The set $\Delta_{deg}$ of $\xi$ with a degenerate level-0 critical point is
   $H^{D-1}$-null by (★), since the Jacobian vanishes there. Two non-antipodal level-0 critical points: under (ND$_n$) the fibre $\ker\binom{M(p)}{M(q)}$ has rank $D-6$ over
   the 4-manifold $\Omega$, so its image is a smooth image of a $(D-2)$-manifold. This is where (ND$_n$) is used, and it is used correctly.
3. **Lemma 3.5** (local constancy via Ehresmann; jump via a Morse chart and a fibration with boundary). Correct. The hypotheses of the
   boundary version are verified: the projection is a proper submersion on $\mathcal Z$, and its restriction to $\partial\mathcal Z$ is a
   submersion because $Z(f_\kappa)\pitchfork\partial E_\pm$ for $|\kappa|<\delta^2/2$, including $\kappa=0$, where the four boundary
   points have $x_1x_2\ne0$. The cycle-count claim is correct.
4. **Lemma 3.6** (Gauss–Green on $\mathcal U_\pm$, then removal of the compact $H^{D-1}$-null set $K_s$ by cut-offs with
   $\int|\nabla\varphi_\delta|\le2^{D+1}\omega_D\sum r_i^{D-1}$). Correct. Dominated convergence applies on both sides because
   $K_s\cap\Delta_{reg}=\emptyset$ and $H^{D-1}(\Delta\cap B_R)<\infty$. There is **no Cantor part and no absolutely continuous part**:
   $N$ is locally constant off $\Delta$, and $\Delta_{sing}$ carries no $H^{D-1}$-mass.
5. **§4.** (a) Continuity of $\Phi$ on $[0,1]$. (b) The heat equation $\partial_t\gamma_t=\sum_i\partial_{x_i}\partial_{y_i}\gamma_t$ for the Mehler kernel,
   checked symbolically in `check_identities_output.txt` and re-derived by hand. (c) Differentiation under the integral, with the uniform bound
   $C(1+|x|+|y|)^4e^{-(|x|^2+|y|^2)/4}$ on compact $t$-intervals. (d) Two integrations by parts against $DN$; the tails are controlled by
   $|DN|(B_R)\le C_nR^{D-1}$ (homogeneity) against Gaussian decay; Fubini is justified. (e) $\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=K$.
   (f) $\Phi'\ge0$ by Mehler, then monotone convergence. All correct.

### 3.3 How the jumps contribute

Each $\xi\in\Delta_{reg}$ has exactly one antipodal pair $\pm p$ of non-degenerate level-0 critical points. They are saddles, because the
Hessian at a level-0 critical point is trace-free (F2). Crossing $\Delta_{reg}$ in the direction $\mathbf v=Y(p)$ changes $N$ by
$J=N_+-N_-$. The constructor proves $|J|\le2$, and in fact $J\in\{-2,0,2\}$ (R1). $J\mathbf v$ does not depend on the choice of $\pm p$,
since both factors pick up $(-1)^n$. The derivative is the surface measure $J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$; nothing else contributes.

### 3.4 Attempts to break it (all failed)

- **Hidden mass on $\Delta_{sing}$, or a non-rectifiable jump set.** Excluded by Lemma 3.4 together with Cor. 3.3. The removal argument in Lemma 3.6
  needs only $H^{D-1}(K_s)=0$ and compactness.
- **$|DN|$ growing at infinity.** $\Delta$ is a cone, so $|DN|(B_R)\propto R^{D-1}$, which the Gaussian kills.
- **Endpoint behaviour at $t\to0,1$.** Handled by $\Phi'\ge0$ and monotone convergence; no uniform bound on $\Phi'$ is needed.
- **Near-diagonal behaviour as $t\to1$.** Since $\Delta$ is a cone, $\operatorname{dist}(t\xi,\Delta)=0$, which gives
  $\Phi'(t)\sim(2\pi(1-t^2))^{-1/2}\int_{\Delta_{reg}}J^2\gamma\,dH^{D-1}$. This is integrable on $[0,1)$ and consistent with
  §10 of the file. I tested this asymptotic by Monte Carlo (§6.3); it agrees.

---

## 4. The two-point Kac–Rice bound (task (ii), second part)

### 4.1 Which events are counted

The bound is
$$\operatorname{Var}N\le\int_0^1\!\!\iint|J(\xi)||J(\eta)||K(p(\xi),p(\eta))|\gamma_t\le4\int_0^1\!\!\iint_{\Delta_{reg}^2}|K|\gamma_t
=\int_0^1\!\!\iint_{(\mathbb S^2(\nu))^2}|K(p,q)|\,p_t(p,q)\,dA\,dA .$$
It counts pairs $(p,q)$ where $p$ is a level-0 critical point (a saddle) of $f_X$ and $q$ is a level-0 critical point of $f_{X^t}$, weighted by $|K(p,q)|$. Every
configuration in $\Delta_{reg}$ is counted, pivotal or not: the bound $|J|\le2$ replaces the pivotality indicator. The factor $\frac14$
in Prop. 5.2 undoes the double counting of $\pm p$ in each of $\xi$ and $\eta$. The weight $p_t$ is the full two-point density of level-0 critical points:
$$p_t=(2\pi)^{-3}(\det\Sigma_t)^{-1/2}\,\mathbb E\big[|\det H_X(p)||\det H_{X^t}(q)|\,\big|\,U_X(p)=0,U_{X^t}(q)=0\big].$$
This is the same structure as BMM Cor. `c:vf`.

### 4.2 Constants: all re-derived

- **(★).** Jacobian $2|\det H|$: $DF$ in orthonormal bases is $\begin{pmatrix}-\sqrt2H&0\\0&0\\ *&I\end{pmatrix}$, so $\det(DF^TDF)=\det(2H^2)$.
- **Lemma 5.1.** Coarea for a linear surjection, with Jacobian $\sqrt{\det TT^*}$. Here $TT^*=A\oplus A$, so the factor is $\det A=\frac14$.
- **Prop. 5.2.** The constant is $\frac14\cdot4\cdot\frac14=\frac14$.
- **Cross-check.** $\int_\Delta\gamma\,dH^{D-1}=\pi\nu^2(2\pi)^{-3/2}(1-2/\nu^2)$, derived in two ways: from (★) with
  $\mathbb E[|\det H|\mid U=0]=2\sigma_n^2$, and from a Rice crossing count of the path $\cos s\,\xi+\sin s\,\zeta$.
- **Lemma 5.3.** $\mathbb E|Z|^4\le8\sigma^4$ for a 2-dimensional Gaussian with $C\le\sigma^2I$; conditioning only decreases covariance; then Cauchy–Schwarz.
- **Proof of A(iii).** $\frac1{8(2\pi)^3}\cdot2^{5/3}\cdot8\pi^2\nu^4=\frac{2^{5/3}}{8\pi}\nu^4$ ✓.

### 4.3 Integrability near the diagonal

- **Time integral (Lemma 5.4).** By the Schur complement, $\det\Sigma_t=\det A\,\det((1-t^2)A+t^2S)$. Minkowski's determinant inequality
  ($3\times3$, PSD) gives $\ge\det A\,((1-t^2)\alpha+t^2\beta)^3$. Using the exact antiderivative,
  $\int_0^1(\alpha+(\beta-\alpha)t^2)^{-3/2}dt=1/(\alpha\sqrt\beta)$. Hence $\int_0^1(\det\Sigma_t)^{-1/2}dt\le2^{5/3}s^{-1/6}$.
- **Behaviour of $s_n$.** $s_n\ge c_1\rho^{10}$ for $\rho\le\rho_1=0.044$, uniformly in $n\ge3$ (Cor. 6.5), so the integrand is
  $O(\rho^{-5/3})\cdot\rho\,d\rho$, which is integrable. Without the $t$-integration, at $t=1$ the density would be $s^{-1/2}\sim\rho^{-5}$, which is not integrable. The
  time integral is therefore essential, and it is done correctly.
- **The exponent 10.** It is sharp: numerically $s_n(\rho)\approx D_4(n)(1-2/\nu^2)\rho^{10}/576$ (§6.2). This matches
  $\det G_4\approx\rho^8D_4/144$ (Lemma 6.4) times $1-g^2\approx(1-2/\nu^2)\rho^2/4$.
- **Antipode.** The same holds there by $s_n(\pi\nu-\rho)=s_n(\rho)$ (Lemma 6.1(c); checked numerically).

### 4.4 Uniformity in $n$

| Ingredient | Range of validity |
|---|---|
| Lemma 5.3 constant $\frac18$ | all $n$ |
| $c_1$, $\rho_1$ (Cor. 6.5) | all $n\ge3$ |
| far-range bound $s_n\ge\frac14(1-14.49/\rho)$ on $[40,\pi\nu/2]$ (Lemma 6.6) | all $n\ge4$ |
| middle range $[\rho_1,R]$ (Prop. 6.9) | only $n\ge n_1(R)$, via Mehler–Heine compactness |

The Mehler–Heine step (Szegő Thm 8.1.1, uniform on compact subsets of $\mathbb C$, derivatives by Weierstrass) is applied correctly:
$s_n$ is a fixed polynomial in $(k,k',k'',\tilde q)$, and $\nu\sin(\rho/\nu)\to\rho$ uniformly on $[a,b]$, $a>0$. The planar
non-degeneracy argument (Lemma 6.7, via an entire symbol) is correct.

### 4.5 The scaling that produces $n^{7/2}$

For $n\ge n_1(R)$, §7 bounds $V(n)$ by
$\frac{2^{5/3}}{4\pi}\big[17.2\nu^2+c(R)^{-1/6}\frac{R^2}2\nu^2+4^{1/6}(1-\frac{14.49}R)^{-1/6}\nu^4(2n+1)^{-1/2}\big]$. I checked each
piece: $3c_1^{-1/6}\rho_1^{1/3}=17.12\le17.2$, $|P_n|\le1$, $\sin\theta\le\theta$, and Cauchy–Schwarz on $\int_0^1|P_n|$.

The main term is
$$n^{7/2}\asymp\underbrace{\operatorname{area}(\mathbb S^2(\nu))}_{\asymp n^2}\times\underbrace{\textstyle\int_{\mathbb S^2(\nu)}|K(p,\cdot)|\,dA=2\pi\nu^2\int_{-1}^1|P_n|}_{\asymp n^{3/2}},$$
the exact analogue of $R^2\cdot\int_{|x|\le R}|J_0|\asymp R^{7/2}$ in the plane. Remark 9.2 ($V(n)\ge c\,n^{7/2}$, because $s_n\le\frac14$) is
correct. So $7/2$ is the limit of any termwise ($|JJK|$) argument, exactly as for BMM.

---

## 5. (ND$_n$), "for all $n$", and the constant $1/(\pi\sqrt2)$

- **(ND$_n$)** is proved for $n\ge n_0=n_1(40)$, and only there is it used for A(i)–(ii). The proof combines Lemma 6.1 (block splitting
  $G_4\oplus G_2$ by the reflection symmetry, checked), Lemma 6.2, Lemma 6.4, Lemma 6.6 and Prop. 6.9, and it is correct.
  - Lemma 6.2: $1-g^2\ge\rho^2/21$, via Gegenbauer bounds; the numerical minimum ratio is $2.72$.
  - Lemma 6.4: divided differences, Hermite–Genocchi, and a Hadamard volume perturbation. The arithmetic
    $0.0246\cdot0.044=0.0010824\le\sqrt{D_4(3)}/24=0.0010851$ is right (it is tight, but correct).
  - Lemma 6.6: energy method. The bound $14.49/\rho$ holds; numerically $\max\rho\beta=5.0$.
- **For $3\le n<n_0$**, (ND$_n$) is only [numerical]: the constructor tested $3\le n\le800$, and my grid checks in §6.2 cover
  $3\le n\le30$. This affects only the explicit A(iii) at small $n$ (R3), not A(i)–(ii).
- **"For all $n$" in A(i)** is justified. For $n<n_0$, $\operatorname{Var}N\le\mathbb EN^2\le n^4\le n_0^{1/2}n^{7/2}$ by Courant
  ($N\le n^2$, since the eigenvalue $n(n+1)$ first occurs at position $n^2+1$). For $n\ge n_0$, §7 applies with $R=40$. So
  $C=\max\{n_0^{1/2},\,\frac94C_{40}+0.2426\cdot(3/2)^{7/2}\}$ is finite but **not effective** (Fix 3). Here $C_{40}\nu^2$ is the sum
  of the first two terms of the §4.5 bound at $R=40$, and I used $\nu^2\le(n+\frac12)^2\le\frac94n^{7/2}$ and
  $(n+\frac12)^{7/2}\le(\frac32)^{7/2}n^{7/2}$ for $n\ge1$. The cases $n=1,2$ ($D<6$, so (ND$_n$) is
  undefined) are covered by Courant. For $n=1$, in fact $N\equiv1$.
- **The constant $1/(\pi\sqrt2)$** is correct as an upper bound for the $\limsup$:
  $\frac{2^{5/3}}{4\pi}\cdot\frac{4^{1/6}}{\sqrt2}=\frac{2^{3/2}}{4\pi}=\frac1{\pi\sqrt2}$, with $\nu^4/\sqrt{2n+1}\le(n+\frac12)^{7/2}/\sqrt2$.
  The factor $(1-14.49/R)^{-1/6}$ tends to 1 as $R\to\infty$, after $n\to\infty$ at fixed $R$; the order of limits is right. The constant is an artefact of
  Cauchy–Schwarz. The method's true limit is
  $\frac1{2\pi}(\frac2\pi)^{3/2}\int_0^\pi\sqrt{\sin\theta}\,d\theta=0.19372$ (Remark 7.1, a sketch). I confirmed
  $\lim\sqrt n\int_{-1}^1|P_n|=1.2172$ and $V(n)/n^{7/2}\to0.194$. At $R=40$ the factor is $1.0778$, giving $0.2426$ ✓.

---

## 6. Numerics (independent code in `/tmp/audit`, not saved in the repository; evidence only)

### 6.1 Independent two-point covariance

I built the $6\times6$ covariance of $(f,\nabla f)(p),(f,\nabla f)(q)$ directly from 3-D geometry, using $P_n(\langle x,y\rangle)$ on the unit
sphere, with the tangent frame at $q$ deliberately rotated by $0.37$ rad. I used `mpmath` with 60 digits.

- $A=\operatorname{diag}(1,\frac12,\frac12)$.
- $s_n(\pi\nu-\rho)=s_n(\rho)$.
- $\det$ agrees with the constructor's `detS_mp` to **15 significant digits** on $(n,\rho)\in\{3,4,7,20\}\times\{0.01,0.3,2,5,11\}$. For example,
  $s_3(0.01)=9.81127679060688\cdot10^{-27}$ and $s_{20}(5)=0.134967020462756$.

### 6.2 The lemma constants and $V(n)$

| Check | Independent value | Claimed / required |
|---|---|---|
| Lemma 6.2: $\min(1-g^2)/(\rho^2/21)$ over $n\in[3,119]\cup\{200,500,10^3,3\cdot10^3,10^4\}$, $\rho\in(0,\sqrt6]$ (cancellation-free series for $g={}_2F_1(1-n,n+2;2;\sin^2\frac\theta2)$) | **2.7187** ($n=3$, $\rho=\sqrt6$) | 2.72; need $\ge1$ |
| Cor. 6.5: $\min s_n/(c_1\rho^{10})$, $n\in\{3,4,5,7,10,20,50,100,300\}$, $\rho\in\{10^{-3},\dots,0.044\}$ | **17.494** ($n=3$, $\rho=0.044$) | 17.5; need $\ge1$ |
| $s_n(10^{-3})/(10^{-30}D_4(n))$ for $n=3,10,100$ | $0.001447,\ 0.001705,\ 0.001736$ | my prediction $(1-2/\nu^2)/576$: $0.001447,\ 0.001705,\ 0.001736$ |
| Lemma 6.6: $\max\rho\beta$ on $[40,\pi\nu/2]$, $n\in\{26,\dots,3000\}$ | **5.000** | $\le14.49$ |
| $\min s_n$ on $[40,\pi\nu/2]$ | $\ge0.22$ | $\ge0.159$ |
| (ND$_n$) grid check: $\min s_n/(c_1\rho^{10})$ on $[0.044,1]$, $3\le n\le30$ (mpmath) | 14.45 ($n=3$, $\rho=1$) | $>0$ |
| (ND$_n$) grid check: $\min s_n$ on $[1,\pi\nu/2]$, $3\le n\le100$ (double) | $8.10\cdot10^{-7}$ ($n=3$, $\rho=1$) | $>0$ |
| $V(3)$, $V(10)/10^{7/2}$, $V(40)/40^{7/2}$ (own quadrature and own $s_n$) | 116.29, 0.4832, 0.2341 | 116, 0.483, 0.234 |

### 6.3 Monte Carlo test of the normalisation of the pivotal identity near $t=1$

Theorem B together with the cone property gives
$$\mathbb E(N(X)-N(X^t))^2=2(\Phi(1)-\Phi(t))\sim2\sqrt{(1-t)/\pi}\int_{\Delta_{reg}}J^2\gamma\le8\sqrt{(1-t)/\pi}\;\pi\nu^2(2\pi)^{-3/2}(1-2/\nu^2).$$
A missing factor in (★), Lemma 5.1 or Prop. 5.2 that made the constructor's bound too small would push the ratio above 1.

Setup: own real spherical-harmonic basis (covariance checked against $P_n$ to $10^{-15}$); own latitude–longitude nodal-component counter
on a $40n\times80n$ grid (8-connectivity for $\{f>0\}$, 4-connectivity for $\{f<0\}$, periodic in longitude, cross-pole adjacency). In the table,
"ratio" means the measured $\mathbb E(\Delta N)^2$ divided by the bound with $J^2=4$.

| $n$ | samples | $1-t$ | $\mathbb E(\Delta N)^2$ | bound ($J^2=4$) | ratio |
|---|---|---|---|---|---|
| 6 | 20000 | $10^{-4}$ | $0.281\pm0.008$ | 0.3601 | $0.780\pm0.022$ |
| 6 | 20000 | $4\cdot10^{-4}$ | $0.557\pm0.012$ | 0.7203 | $0.774\pm0.016$ |
| 10 | 8000 | $10^{-4}$ | $0.834\pm0.024$ | 0.9723 | $0.857\pm0.024$ |
| 10 | 8000 | $4\cdot10^{-4}$ | $1.685\pm0.039$ | 1.9447 | $0.866\pm0.020$ |

What this shows:

- All observed jumps $N(X)-N(X^t)$ are even, consistent with $J\in\{-2,0,2\}$ (R1) and antipodal pairing.
- The ratio is $<1$ and grows with $n$. Its $t\to1$ limit is the $\gamma$-weighted fraction of $\Delta_{reg}$ with $J\ne0$, which is
  large but not 1: $J=0$ occurs when the two antipodal saddles' changes cancel.
- The sample variances agree with the constructor's Monte Carlo: $\operatorname{Var}N/n^2\approx0.101$ ($n=6$) and $0.113$ ($n=10$; the constructor reports $0.115$ at $n=10$).

This is a sanity check of the constants only, not a proof. Grid artefacts can bias $\mathbb E(\Delta N)^2$ either way: an unresolved
narrow neck hides a true jump, and a spurious local change adds one. I reran the first 3000 $n=6$ samples (same seed) on a grid
twice as fine ($80n\times160n$). It gave $\mathbb E(\Delta N)^2=0.2640$ and $0.5120$ at $1-t=10^{-4}$ and $4\cdot10^{-4}$, against
$0.2640$ and $0.5200$ on the standard grid, and the mean and variance of $N$ agreed to three digits. The resolution bias is therefore
about $2\%$ at most, and it does not affect the conclusion that the ratio is below 1.

---

## 7. Further items checked (no action needed)

- **Standing fact F1 (one-point covariance).** $A=\operatorname{diag}(1,\frac12,\frac12)$, from $k''(0)=-P_n'(1)/\nu^2=-\frac12$.
- **Standing fact F2 (Hessian).** Bochner gives $\mathbb E|H|_F^2=1-\nu^{-2}$ and $\sigma_n^2=\frac18-\frac1{4\nu^2}$. Independence of $(a,b)$ from $(f,\nabla f)(p)$
  follows by rotation equivariance. With the Hermitian covariance $\operatorname{Cov}(Z,V)=\mathbb E[Z\bar V]$, the multipliers $e^{2i\varphi},e^{i\varphi},e^{3i\varphi}$
  are as stated, and $w$, $\bar w$ together cover all real covariances.
- **Standing facts F3, F6.** Antipodal symmetry and homogeneity are used correctly throughout, including the sign rule $J\mathbf v$.
- **Lemma 6.3.** The great-circle spectral data ($w_j=a_ja_{n-j}$, $\lambda_j=(n-2j)/\nu\in(-1,1)$), the moments $m_2,m_4,m_6$, $D_4(n)$ and its
  monotonicity are correct.
- **Cited theorems, hypotheses checked.**
  - Federer 3.2.3/3.2.46 (area formula; smooth $F$ from a $(D-1)$-manifold).
  - Ehresmann, including the boundary version.
  - Morse lemma (non-degenerate critical point of $g=f_{\xi_0}/k_0$).
  - Gauss–Green on $C^1$ domains.
  - Mehler / OU (for $N\in L^\infty$).
  - Minkowski's determinant inequality ($3\times3$ PSD).
  - Szegő (4.7.14), §4.7, (7.33.1) ($\lambda>0$), (4.24.2), Thm 8.1.1 ($\alpha=\beta=0$).
  - Hermite–Genocchi (in $L^2$, for the mean-square-smooth stationary process).
  - The Weierstrass product inequality ($\mu_i\in[0,1]$).
  - Courant (first index of the eigenvalue $n(n+1)$ is $n^2+1$).
- **Tagging.** §9.3 (Kostlan, $O(n)$) and §10 (lower bound) are correctly tagged [sketch]/[open], and nothing there is claimed as proved.
- **Monte Carlo agreement.** The constructor's Monte Carlo ($\operatorname{Var}N/n^2\approx0.12$) is consistent with mine.
