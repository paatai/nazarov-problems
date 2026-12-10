# Hostile audit D (fourth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile auditor, fourth pass, 2026-12-10. Audited: `constructor_D.md` (version 1, 1137 lines) and `code_D/`, against the final
paper `paper/reflectionless-products/main.tex` (version 3). Code of this audit: `code_hostile_D/` (mpmath and scipy, one core, `nice -n 10`).
`blind_reconstruction_D.md` and `code_blind_D/` were not read. Third-party sources consulted were downloaded to `/tmp` only.

STATUS: COMPLETE.

## 0. Verdict

**Overall: VALID WITH FIXES.** No fatal or serious error was found. Every [proved] item survived a line-by-line check: limit interchanges,
cited hypotheses, quantifiers and constants. The fixes are one moderate credit correction (M1: Lemma P is the known fractional Weyl lemma, and
Theorem HL′ is known at the level of functions) and five minor fixes (m1–m5). All of them are fully specified in §1 and none changes a statement.
All thirteen stored outputs of `code_D/` were reproduced exactly. The numbers $r_*$ and $p_*$ were confirmed independently by a closed form for $Q$
and by a formula-free computation of the two-atom threshold.

| # | Claims in `constructor_D.md` | Verdict |
|---|---|---|
| 1 | Lemma 1, Lemma 2: mollification, $L$ commutes with translations, $L\nu_\varepsilon\equiv0$ | **VALID WITH FIXES** (m1) |
| 2 | Lemma P: a $\sigma$-harmonic measure has a continuous density and satisfies the interval Poisson formula | **VALID WITH FIXES** (m1); credit M1 |
| 3 | Theorem HL′: $\nu=(a\,t_+^{\sigma-1}+b\,t_+^\sigma)dt$, by Choquet–Deny | **VALID**; credit M1 |
| 4 | Theorem HL, Remark G(a): (H1) excludes $t_+^{\sigma-1}$ | **VALID** |
| 5 | Lemma 3, Lemma HS, Lemma 4 | **VALID** (m3, cosmetic) |
| 6 | Lemma D and its use of Theorem F | **VALID** |
| 7 | Theorem GAP (i)–(iii), Corollary GAP2, Corollary E | **VALID** |
| 8 | Theorem G, Corollary G1 | **VALID** |
| 9 | Lemma SA, Theorem AH (a)–(d), $r_*>2$ | **VALID** |
| 10 | Theorem IA | **VALID WITH FIXES** (m2) |
| 11 | §6: Proposition 6.1, Lemma AC (missing) and its [conditional] consequences | **VALID WITH FIXES** (m5) |
| 12 | §7: numerics (N1)–(N6); $r_*\approx2.227,\,2.404,\,2.727$ | **VALID**: reproduced and independently confirmed |
| 13 | Citations [Bu], [De], [CDL] | **VALID WITH FIXES** (m4) |
| 14 | Novelty claims (§3 Remark (c), §9) | **VALID WITH FIXES** (M1) |

## 1. Findings by severity

### Fatal

None.

### Serious

None.

### Moderate

**M1 (credit: Lemma P and Theorem HL′ are known in substance).**
* *Where.* §3, Remark (c) (lines 355–361): "New here, as far as we can tell: … the passage from measures to functions (Lemma P)". Also §9,
  lines 1125–1127: "We did not locate a reference with exactly our hypotheses (positive measures, distributional equation, restricted
  growth)". And the presentation of HL′ in §2 (line 322), which names no precise source for the function-level result.
* *Problem.*
  * Lemma P is the fractional Weyl lemma. For functions $u\in L^1_\sigma$ that are $\sigma$-harmonic in the sense of distributions it is
    classical: K. Bogdan, T. Byczkowski, Studia Math. 133 (1999) 53–92, p. 65; M. M. Fall, T. Weth, Commun. Contemp. Math. 18 (2016), Lemma 2.6;
    M. M. Fall, Proc. Amer. Math. Soc. 144 (2016) 2587–2592, eq. (2.5). These sources state $u=u\star\Psi_{r_0}$ a.e. in $\Omega_{4r_0}$, where
    $\Psi_{r_0}$ is the ball Poisson kernel averaged over radii. That is exactly Step 2 of Lemma P. The passage from functions to Radon measures
    with restricted growth (mollify, apply the function case, pass to the limit) is routine.
  * At the level of functions, Theorem HL′ is the case $D=(0,\infty)$ of the Martin representation of K. Bogdan, T. Kulczycki, M. Kwaśnicki,
    Probab. Theory Related Fields 140 (2008) 345–381, Theorem 3, which allows exterior data given by a measure (Definition 1, "outer charge").
    For $d=1>\alpha=\beta$ the half-line is Greenian and both $0$ and $\infty$ are accessible, so $\partial_MD=\{0,\infty\}$. The Martin
    kernels are $x^{\sigma-1}$ and $x^\sigma$, and the outer charge cannot charge the accessible point $0$, which is HL′ Step 1.
  * The constructor already calls the half-line Martin kernels "classical" (line 357). The overclaim is the "new" label for Lemma P.
* *Fix (exact).*
  * In §3 Remark (c), replace "the passage from measures to functions (Lemma P)" by: "a self-contained proof, at the level of measures,
    of the fractional Weyl lemma (Lemma P; the version for functions is [BB99, p. 65], [FW16, Lemma 2.6], [Fa16, (2.5)])".
  * After "The half-line Martin kernels are classical in potential theory for stable processes." add: "At the level of functions,
    Theorem HL′ is the case $D=(0,\infty)$ of [BKK08, Theorem 3]. What is new here is the proof by the Choquet–Deny theorem, which
    works directly with measures."
  * In §9, replace the sentence "We did not locate a reference with exactly our hypotheses (positive measures, distributional equation,
    restricted growth), hence the self-contained proof of Theorem HL′." by: "At the function level it is [BKK08, Theorem 3] with $D=(0,\infty)$.
    Combined with the fractional Weyl lemma ([BB99, p. 65], [FW16, Lemma 2.6], [Fa16, (2.5)]; Lemma P is its version for measures), this gives
    Theorem HL′. The proof given here, by the Choquet–Deny theorem, is self-contained."
  * Add these references to §9: [BB99] K. Bogdan, T. Byczkowski, Studia Math. 133 (1999) 53–92; [FW16] M. M. Fall, T. Weth, Commun. Contemp.
    Math. 18 (2016) 1550012; [Fa16] M. M. Fall, Proc. Amer. Math. Soc. 144 (2016) 2587–2592; [BKK08] K. Bogdan, T. Kulczycki, M. Kwaśnicki,
    Probab. Theory Related Fields 140 (2008) 345–381. No mathematical change is needed.

### Minor

**m1 (Lemma 2(c), Lemma P: $O_\varepsilon$ is closed).** Lines 207–208 define $O_\varepsilon=\{x:(x-\varepsilon,x+\varepsilon)\subset O\}$. For $O=(c,d)$ this
is the closed interval $[c+\varepsilon,d-\varepsilon]$, so "$\varphi\in C_c^\infty(O_\varepsilon)$" (lines 207, 221) is not meaningful as written. *Fix:* define
$O_\varepsilon=\{x:[x-\varepsilon,x+\varepsilon]\subset O\}$, which is $(c+\varepsilon,d-\varepsilon)$. Every later use still holds with the same choices, because
each is made with a strict margin: $\bar I\subset O_\varepsilon$ in Steps 1 and 3, and $[x-r,x+r]\subset O_\varepsilon$ in Step 2, where
$[A-3\delta,B+3\delta]\subset O$ and $\varepsilon<\delta$. The conclusion "$L\nu_\varepsilon\equiv0$ on $O_\varepsilon$" is unaffected, since
$L\nu_\varepsilon$ is continuous on $\mathbb R$.

**m2 (Theorem IA: quantifier).** The statement (line 859) says "For every $\delta>0$ there is $d_1>0$ …", but the proof (line 865) fixes
"$\delta>0$ so small that $J\subset(\frac12,1)$". *Fix:* after "For every $\delta>0$" insert "(it suffices to treat small $\delta$, since the
conclusion for $\delta$ implies it for every $\delta'>\delta$)".

**m3 (Lemma 3(a): constant).** In both cases on line 387 the bound is $P(x,y)\le c_\sigma x^\sigma|y|^{-1-\sigma}$, so
$P[g](x)\le c_\sigma M_gx^\sigma$; the factor $2$ on lines 371 and 388 is unnecessary. This is harmless; the fix is optional: replace
$2c_\sigma$ by $c_\sigma$.

**m4 (wrong authors in [CDL]).** Lines 160–163 and 1117 attribute DCDS 36 (2016) 1721–1736 = arXiv:1409.4106 to "W. Chen, L. D'Ambrosio,
Y. Li".
* That paper is W. Chen, C. Li, L. Zhang, T. Cheng, *A Liouville theorem for α-harmonic functions in $\mathbb R^n_+$*, Discrete Contin. Dyn.
  Syst. 36 (2016), no. 3, 1721–1736, doi:10.3934/dcds.2016.36.1721. The published author order is L. Zhang, C. Li, W. Chen, T. Cheng.
* Chen–D'Ambrosio–Li is a different paper, *Some Liouville theorems for the fractional Laplacian*, Nonlinear Anal. 121 (2015) 370–381.
* The mathematical warning itself is correct. Theorem 1 of arXiv:1409.4106 assumes only $u\in L_\alpha$, $u>0$ on $\mathbb R^n_+$, $u\equiv0$
  outside, and $\alpha$-harmonicity in the sense of distributions (tested on $C_0^\infty(\mathbb R^n_+)$).
* The function $u=(x_n)_+^{\alpha/2-1}$ satisfies all of these: the test reduces to the one-dimensional $\sigma$-harmonicity of $x_+^{\sigma-1}$,
  confirmed again in check (C) of §3 below.
* The proof breaks where it asserts that $u$ is bounded on $D_{R,r}$ up to $\{y_n=0\}$; that step cites boundary regularity [RS].
* *Fix:* replace the tag and entry by "[CLZC] W. Chen, C. Li, L. Zhang, T. Cheng, Discrete Contin. Dyn. Syst. 36 (2016) 1721–1736;
  arXiv:1409.4106". On line 160 write "Theorem 1 of the arXiv version, as literally stated (the published version was not seen)".

**m5 (two overstatements about Lemma AC).**
* Line 75 (summary): "Equivalently, by Lemma P, it has a continuous density there." This is not an equivalence. Take a continuous density on
  $J$ that vanishes on a closed nowhere dense set $E\subset J$ of positive length. Then $J\subset\operatorname{supp}\nu$, while "$W_\nu=c$ $\nu$-a.e."
  gives nothing on $E$. §6.2 (lines 996–997) states only the correct direction.
* Lines 77–78 ("It would fail exactly for (unknown) examples with a singular part inside the interior of the support") and line 1011
  ("A counterexample would have a singular part inside the interior of its support"). A counterexample needs only $m_1|_J\not\ll\nu$. That can
  also happen for an absolutely continuous $\nu|_J$ whose density vanishes on such a set $E$.
* *Fix:*
  * Line 75: "By Lemma P it then has a continuous density there."
  * Lines 77–78 and 1011: "A counterexample would have $m_1|_J\not\ll\nu$ for some open interval $J\subset\operatorname{supp}\nu$: a singular part
    inside $J$ (for instance dense atoms), or a density vanishing on a set of positive length in $J$."

**Checked and found correct (no finding).**
* The use of Deny's theorem; the text of [De] was obtained (§2, item 2).
* The use of Bucur's Theorem 2.10 (§2, item 1).
* The stored output `code_D/interval_atom_scan_b05.out` was written by an earlier revision of the script: its header line lacks
  "mode=scan". Every number is identical (§3).

## 2. Item-by-item checks

### Item 1 — Lemma P (and Lemmas 1, 2): VALID WITH FIXES (m1)

* *Commutation and mollification.* $\nu_\varepsilon=\nu\star\eta_\varepsilon$ is $C^\infty$ and lies in $L^1_\sigma$; restricted growth passes to $\nu_\varepsilon$
  because $(1+|t|)^{-1-\beta}$ is comparable to its translates by at most $1$.
  * For $\varphi\in C_c^\infty((c+\varepsilon,d-\varepsilon))$, $L(\varphi\star\check\eta_\varepsilon)=(L\varphi)\star\check\eta_\varepsilon$: $L$ is a convolution
    operator on $C_c^\infty$ and commutes with translations.
  * Fubini is justified by $|L\varphi(\tau)|\le C_\varphi(1+|\tau|)^{-1-\beta}$ (`lem:derivative`(a)).
  * Hence $\int\varphi\,L\nu_\varepsilon=0$, and $L\nu_\varepsilon\equiv0$ on the open set by continuity (Lemma 1(a)).
* *Bucur's formula.* [Bu, Theorem 2.10] (arXiv text checked in this audit) needs $g\in L^1_s\cap C(\mathbb R^n)$, and then gives
  that $u_g$ is the unique pointwise continuous solution of $(-\Delta)^su=0$ in $B_r$, $u=g$ off $B_r$.
  * Here $g=\nu_\varepsilon\in C(\mathbb R)\cap L^1_\sigma$.
  * $\nu_\varepsilon$ itself is such a solution on $I$, because $L$ is a positive multiple of $(-\Delta)^\sigma$.
  * So uniqueness gives $(\mathrm P_\varepsilon)$. The hypotheses hold exactly.
* *Averaging over radii.*
  * The averaged kernel $m(z)=\delta^{-1}\int_\delta^{2\delta}a_r(z)\mathbf 1_{|z|>r}dr$ is continuous: it vanishes as $|z|\downarrow\delta$, and the
    singularity $(1-w^2)^{-\sigma}$ is integrable.
  * $m(z)\le C_\delta(1+|z|)^{-1-\beta}$.
  * Hence $\rho(x)=\int m(\tau-x)d\nu(\tau)$ is continuous (dominated convergence, using restricted growth), and $\nu_\varepsilon\to\rho$ locally
    uniformly.
* *Far part.* The cut-off $\chi$ is $1$ on $\bar I+[-\eta,\eta]$, so $P_I(x,\cdot)(1-\chi)$ is continuous and bounded by $C(1+|y|)^{-1-\beta}$.
  The near part uses the convergence of the averaged densities. Both limits are justified.
* *Continuity of the density.* Correct.
* *Only issue:* the closed set $O_\varepsilon$ (m1).

### Item 2 — Theorem HL′: VALID (credit M1)

* *The convolution equation.* With no atom at $0$ (Step 1), the centre Poisson formula at $x$ with radius $\theta x$, together with the scaling
  $P_{(x(1-\theta),x(1+\theta))}(x,y)=x^{-1}p(y/x)$, gives a positive solution of $F=F\star q$ on the group $\mathbb R$ (logarithmic variables).
* *Deny's theorem.* Text obtained (Sém. Brelot–Choquet–Deny 4 (1959/60), exposé 5).
  * Standing assumptions: §2, "la mesure donnée étant quelconque", so $\sigma$ is any positive Radon measure, bounded or not. §5: $G$ has a
    countable base.
  * Harmonic exponentials: $\int f(-t)\,d\sigma(t)=1$ (§5).
  * **Théorème 3′** (p. 5-10): "Lorsque le support de la mesure σ engendre tout le groupe G, les mesures harmoniques sont les mesures dont
    la densité h par rapport à la mesure de Haar est donnée par [h(x)=∫f(x)dν(f)], où ν est une mesure positive … portée par l'ensemble
    borélien des exponentielles harmoniques ; cette représentation est unique."
  * §6 adds: "Lorsque n = 1, il y a au plus deux exponentielles harmoniques."
  * The constructor's $\tau=q(-t)dt$ is unbounded, which Deny allows. Its support has nonempty interior, so it generates $\mathbb R$; and
    $\mathbb R$ has a countable base. All hypotheses hold.
* *Convexity and the two roots.*
  * $\Phi$ is the Mellin transform of a positive function, hence strictly convex where finite.
  * $\Phi(\sigma)=\Phi(1+\sigma)=1$ follows from applying Steps 0–2 to $\mu_\gamma=t_+^\gamma dt$, $\gamma\in\{\sigma-1,\sigma\}$. Both are $\sigma$-harmonic
    on $(0,\infty)$ (Remark `rem:classical`), and independently, check (C) of §3 verifies the Poisson formula for $x^{\sigma-1}+3x^\sigma$.
  * Hence the set of harmonic exponentials is exactly $\{\sigma,1+\sigma\}$.
  * Check (A) of §3 confirms exactly two sign changes of $\Phi-1$ and positive second differences.
* *No atom at $0$.* Correct. It is also consistent with [BKK08, Theorem 3]: an outer charge cannot charge an accessible boundary point.

### Item 3 — Theorem HL and Remark G(a): VALID

* Step 1 (`lem:pointwise`, under (H1)) and step 2 (`lem:derivative`(b)) give $\sigma$-harmonicity on $(0,\infty)$; then HL′ applies.
* (H1) excludes $a>0$: the integrand $|t-\tau|^{-\beta}t^{\sigma-1}\tau^{\sigma-1}$ is homogeneous of degree $-2$ on $(0,1)^2$, so the
  double integral diverges logarithmically at the origin.
* This is consistent with main.tex (line 1517, Proposition `prop:G`): $t_+^{\beta/2-1}dt$ is not $k$-reflectionless.

### Item 4 — Theorem GAP, Corollaries GAP2 and E: VALID

* *Decomposition (5.1).* The signs are right: on $[b+\varepsilon,\infty)$, $k(t-\tau)-k(s-\tau)=(\tau-s)^{-\beta}-(\tau-t)^{-\beta}\le0$. Also
  $m_\varepsilon=\nu([b,b+\varepsilon))>0$, because $b\in\operatorname{supp}\nu$ and $\nu((a,b))=0$.
* *Window averaging.*
  * Every term is integrable against $\nu|_{[b,b+\varepsilon)}$.
  * The self-interaction term vanishes by antisymmetry. Absolute convergence is exactly (H1) on $[b,b+\varepsilon)^2$; this is where (H1) enters,
    together with `lem:pointwise`.
  * $D_\varepsilon(t)\le D_\varepsilon(b)$ by monotonicity of $(\tau-t)^{-\beta}$ in $t$.
* *Limit $\varepsilon\downarrow0$.*
  * $D_\varepsilon(b)\downarrow D_0$ by monotone convergence (nonpositive integrand, increasing domains).
  * $D_0>-\infty$ gives admissibility of $b$.
  * `lem:field`(b) with $\nu(\{b\})=0$ gives $W_\nu(b)=W_\nu(s)+A(b)+D_0$.
  * $W_\nu(b-)=W_\nu(b)$ follows by monotone convergence from the left.
* *Parts (ii) and (iii).* Reflection gives (ii). Strict decrease (`lem:gap`) gives (iii): $c\le W(b-)<W(a+)\le c$.
* *Corollaries.* GAP2 (via Theorem F for compact support) and E are correct.
* Theorem GAP(iii) answers `prob:gaps` (main.tex line 1521) under (H1). The paper (line 1538) had reduced the problem to "$W_\nu\to c$ at a
  non-atom endpoint"; the constructor correctly shows that the one-sided inequality suffices.

### Item 5 — Lemma D, Theorem F; Lemmas 3, HS, 4: VALID (m3)

* *Lemma 3(a)–(c).*
  * The dilation identity $L(\varphi\circ D_\lambda)=\lambda^\beta(L\varphi)\circ D_\lambda$ holds.
  * Fubini is justified, since $-1-\beta+\sigma=-1-\sigma$.
  * The bounds hold; m3 is cosmetic.
  * Interval data: separated data in (b), continuous data in (c), with derivative bounds on compacts.
* *Lemma HS.* The limit $P_{(\varepsilon,1/\varepsilon)}\to P$ is used; (N4) confirms it.
* *Lemma 4.* Continuity of the field near points where the measure has a bounded density.
* *Lemma D.* Theorem F is applied only to the finite measure $\nu_0\le\nu$, which inherits (H1) and is $k$-reflectionless by `lem:pointwise`.

### Item 6 — Theorem G, Corollary G1, Lemma SA, Theorem AH, Theorem IA: VALID (m2)

* *Lemma SA.* Checked line by line.
  * (b) $\psi(1)=-A_\sigma$: the atom contributes $k(0)-k(1)=-1$, the density $1-Q(1)$.
  * (c) $M_{ij}=k(y_i-y_j)-|y_j|^{-\beta}Q(y_i/y_j)$, by homogeneity of $k$.
  * (d) Monotonicity, limits, and $|\psi(r)|\le2^\beta r^{-\beta}+c_\sigma B(\sigma,\sigma)r^{-\sigma}$.
* *Theorem AH.*
  * (a) Both directions hold. Sufficiency uses (H1) for isolated atoms plus a density bounded near $0$, and `lem:pointwise` in the converse
    direction.
  * (b) $F$ is strictly increasing, with $F(1+)=-\infty$ and $F(\infty)=+\infty$. The sign analysis of the $2\times3$ system was confirmed by a
    formula-free computation (§3).
  * $r_*>2$ via $F(2)<0$, confirmed: $F(2)=-0.2249$, $-0.3788$, $-0.5893$ for $\beta=0.3,0.5,0.8$.
  * (c) The implicit-function and rank argument, and (d), hold.
* *Theorem IA.*
  * The Neumann series for $T_d$ satisfies $|||T_d\rho|||\le C\|\rho\|$, with smallness from the factor $(x(d-x))^\sigma$.
  * Fubini is justified uniformly for $y\in(0,d)$, since $1-y\ge\frac34$.
  * The determinant perturbation is $O(d)$; the intermediate value theorem then gives $p$; the kernel is one-dimensional with positive entries.
  * The numerical curve gives $p(d)-p_*\approx0.21\,d$ for $\beta=0.5$ ($d=0.001,\dots,0.02$), consistent with the $O(d)$ perturbation.
  * Only issue: the quantifier on $\delta$ (m2).

### Item 7 — §6 and the labels: VALID WITH FIXES (m5)

* Proposition 6.1 is correct.
* The [conditional] list after Lemma AC is correctly labelled: each item follows from the proofs once $W_\nu$ is Lebesgue-a.e. constant on
  the interior of the support.
* All [numerical] items are labelled as evidence only.
* m5 corrects two overstatements.

## 3. Numerical checks

**Reruns of `code_D/`** (one core each, `nice -n 10`, outputs in `/tmp/rerunD`, `/tmp/rerunD2`). The reproduced outputs are:
* `check_kernel`, `check_kernel_tail`, `r_star_scan`;
* `atoms_halfline` for $\beta=0.3,0.5,0.8$;
* `two_atoms_b05`, `field_check_dps30`;
* `interval_atom` in modes `curve` ($\beta=0.3,0.5,0.8$), `conv` and `scan` ($\beta=0.5$).

All thirteen are identical to the stored files, apart from runtime-warning lines and the scan header noted in §1. Key values:
* N1′: residuals at most $3\cdot10^{-41}$.
* `r_star_scan`: $r_*=2.013937$ ($\beta=0.02$), $2.226769788$ ($0.3$), $2.403968962$ ($0.5$), $2.727222709$ ($0.8$), $2.984882712$ ($0.99$), with
  $F(2)<0$ in each case.
* $A_\sigma/(c_\sigma K_\sigma)=C_*$ (for example $1.5$ at $\beta=0.5$).
* Direct field residuals between $10^{-14}$ and $10^{-19}$.
* Positive weights for $\{0,0.7,0.95\}$, $\{0,0.5,0.9\}$ and $\{0,0.8,0.97,0.995\}$.
* `interval_atom`: $p(0.001)=0.5842353015$ ($\beta=0.5$), and the `conv` file is stable in $N$ to 12 digits.

**Independent checks** (`code_hostile_D/`).

| script | output | what it checks | result |
|---|---|---|---|
| `indep_rstar.py` (mpmath, 30 digits) | `indep_rstar.out` | closed form $Q(r)=A_\sigma r^{1-\sigma}\,{}_2F_1(1,1+\sigma;1+2\sigma;1-r)$ (Gradshteyn–Ryzhik 3.197.1) against direct quadrature | agreement; the differences, about $7\cdot10^{-6}$ ($\beta=0.3$), $2\cdot10^{-9}$ ($0.5$) and $10^{-14}$ ($0.8$), are the truncation error of the plain quadrature |
| | | $r_*$ from the closed form | $2.22676978810272$, $2.40396896210334$, $2.72722270929054$; $p_*=0.550919001442$, $0.584021251620$, $0.633326608570$ |
| | | $\psi(r)$ by direct quadrature of the field of $\omega_{-1}$, at $r=0.3,0.9,1.5,2,10$ | equals $k(1-r)-Q(r)$ to 15 digits |
| | | formula-free two-atom threshold: null vector of the $2\times3$ system from direct field quadratures, bisection in $s$ | $1/s=2.22677117$, $2.40396896$, $2.72722271$; $n_0>0$ above $r_*$ and $<0$ below. The offset of $1.4\cdot10^{-6}$ at $\beta=0.3$ comes from the slow tail of the plain quadrature |
| `indep_phi_poisson.py` (scipy) | `indep_phi_poisson.out` | (A) $\Phi(\lambda)$ on a grid, $\beta\in\{0.3,0.5,0.8\}$, $\theta\in\{0.3,0.6,0.95\}$ (other $\theta$ than (N1)) | $\lvert\Phi(\sigma)-1\rvert,\lvert\Phi(1+\sigma)-1\rvert\le1.2\cdot10^{-15}$; exactly two sign changes of $\Phi-1$, in the cells containing $\sigma$ and $1+\sigma$; all second differences positive (minimum $2.85\cdot10^{-4}$) |
| | | (B) off-centre Poisson formula for $\omega_{-1}=\delta_{-1}+c_\sigma t_+^\sigma(1+t)^{-1}dt$ on $(0.5,1.5)$ at $0.7$, $(0.5,5.5)$ at $5.2$, $(0.05,0.35)$ at $0.33$ | relative error at most $2.9\cdot10^{-10}$ |
| | | (C) off-centre Poisson formula for $x^{\sigma-1}+3x^\sigma$ | relative error at most $3.2\cdot10^{-9}$ |

The closed form for $Q$ is new to this audit and is not needed by any proof. It gives a one-line evaluation of $F$:
$F(r)=A_\sigma r^{1-\sigma}\big[1-{}_2F_1(1,1+\sigma;1+2\sigma;1-r)\big]-(r-1)^{-\beta}$. It could replace the quadrature in `r_star_scan.py` (optional).

## 4. Literature and novelty

**Searches done.**
* OpenAlex, works citing: Jaye–Nazarov 2013 (W1641578578), Jaye–Nazarov I (W1917303945, W2884476344), Jaye–Nazarov II (W2046368230) and
  Jaye–Nazarov–Reguera–Tolsa (W2263340396). That is 2, 4, 11, 15 and 14 citing entries, all titles read.
* Web searches: fractional Weyl lemma; Martin representation on open sets; half-line Martin kernels; half-space Liouville theorems;
  reflectionless measures for odd power kernels on the line.
* Primary texts obtained: [De] (full text); [Bu, Theorem 2.10] (arXiv text); [BKK08] (arXiv version: Theorems 2–3 and Definition 1);
  [Fa16, §2]; arXiv:1409.4106.
* None of the citing works treats one-dimensional product reductions, half-lines, or gaps with atoms. The 2026 preprint arXiv:2609.32179
  (rigidity of reflectionless Riesz measures) concerns integer-dimensional measures on Lipschitz graphs, which is problem N052, not N060.

**Labels.**

| claim | label |
|---|---|
| Lemma P | **KNOWN IN SUBSTANCE**: fractional Weyl lemma for functions ([BB99, p. 65], [FW16, Lemma 2.6], [Fa16, (2.5)]); the measure version is a routine extension (M1) |
| Theorem HL′ | **KNOWN IN SUBSTANCE** at the level of functions ([BKK08, Theorem 3] with $D=(0,\infty)$, Martin kernels $x^{\sigma-1}$, $x^\sigma$); the proof by Choquet–Deny is a **new route, as far as we can tell** |
| Theorem HL | **NEW AS FAR AS WE CAN TELL** as a classification of $k$-reflectionless measures. It is a short consequence of HL′, `lem:pointwise` and (H1). Half-space Liouville theorems assume regularity up to the boundary, which removes $x^{\sigma-1}$; here (H1) does that |
| Theorem GAP (answers `prob:gaps` under (H1)), Corollaries GAP2, E | **NEW AS FAR AS WE CAN TELL**; `prob:gaps` is posed in the project's own paper and appears nowhere else |
| Theorem G, Corollary G1 | **NEW AS FAR AS WE CAN TELL** |
| Lemma SA, Theorem AH ($r_*$, every number of gaps) | **NEW AS FAR AS WE CAN TELL** |
| Theorem IA | **NEW AS FAR AS WE CAN TELL** |

**Citations checked.**
* [Bu] Bucur, Theorem 2.10: correct use.
* [De] Deny, Théorème 3′ and §6: statement and hypotheses as used. Optionally add the page: "exposé 5, p. 5-10".
* [CDL]: wrong author list (m4).
* M. Riesz's interval Poisson kernel and the [BGR] form: standard.

## 5. Code of this audit (`code_hostile_D/`)

| script | output | runtime |
|---|---|---|
| `indep_rstar.py` | `indep_rstar.out` | under 1 min, one core, `nice -n 10` |
| `indep_phi_poisson.py` | `indep_phi_poisson.out` | under 1 s |
