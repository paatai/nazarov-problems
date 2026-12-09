# Hostile audit of constructor A — central-section-perimeters (N114, Gardner's Problem 7.6, existence form)

Curated by Paata Ivanisvili

Object audited: `constructor_A.md` (first pass, status line dated 2026-12-09), its code `code_A/`, and ledger entries A1–A10 of `NOTE.md`.
Scratch code and outputs: `code_hostile_A/` (at most 2 threads, `nice -n 10`; nothing was written to `code_A/`):
- `h1_multipliers_constants.py` / `.out`: Lemma X multipliers from independent sources, the $(l+1)|c_{l,q}|^2$ bound, the sharp per-degree
  constant, and all constants of Theorem A in 50-digit arithmetic;
- `h2_theoremA_check.py` / `.out`: Theorem A at the edge of its hypotheses, for polynomial bodies with exact derivatives
  (difference identity, Lemma 3.2 bounds, Lemma X on $F=Vg$, stability ratio), plus an adversarial high-fibre-frequency family;
- `h3_fold_independent.py` / `.out`, `h3b_fold_near_equator.py` / `.out`: an independent construction of the Theorem C bodies, using a different
  discretization from `code_A/revolution_branches.py`, with direct recomputation of $\mathrm{per}(s)$.

## Verdicts at a glance

| Item | Claim(s) | Verdict |
|---|---|---|
| 1 | §1: Lemma 1.1 ($N\ge0$), Lemma 1.2, Lemma 1.3 (difference identity, $W$, $V$, first variation) | **VALID** |
| 2 | §2: Lemma X (Peter–Weyl, $SS^2\cong SO(3)$, multipliers, $C_X$, $s>3/4$) | **VALID** ($C_X$ is valid but not sharp; the sharp constant is numerically $2\pi$) |
| 3 | §3: Lemmas 3.1–3.2, Theorem A, Corollaries A.1–A.3 | **VALID WITH FIXES** (m1, m3: notation only) |
| 4 | §4: Propositions 4.1–4.2; Rusu 2008 reference | **VALID** |
| 5 | §5: Proposition 5.1 | **VALID** |
| 6 | §7: Lemma 7.1 and its converse, Theorem B (i)/(ii), convex ⟹ (ii) with $c=1$, Theorem B′, HNRZ credit | **VALID WITH FIXES** (m4: "Lipschitz" must read "locally Lipschitz") |
| 7 | Theorem C (fold bodies) | **VALID WITH FIXES** (m5: two routine steps to write out) |
| 8 | §8 (A9, polytopes) | the **[conditional]** label is appropriate; our reading of Yaskin's proof supports the condition (m9) |
| 9 | §10 numerics; labels | **VALID** (every number reproduced from the `.out` files; m6, m7) |
| — | §6 (Lemma 6.1, Proposition 6.2): spot check, not on the checklist | **VALID**; the FIO remark is correctly tagged as a sketch |
| 10 | Novelty | Theorem A and Theorem C: NEW AS FAR AS WE CAN TELL. Lemma X: method standard, estimate new as far as we can tell (likely "routine" to experts). Theorem B: $C^1$ case KNOWN (HNRZ, reported), convex non-smooth and zone-local cases new as far as we can tell. See §N |

## Issues, ranked

**Fatal.** None found.

**Serious.** None found.

**Minor** (each fully specified):
- **m1 (Corollary A.1, lines 162–166).**
  - The letter $r$ denotes two different numbers: the arbitrary $r$ in "$\lVert\rho/r-1\rVert_{C^2}\le0.09$ for some $r>0$", and $r=c/2\pi$ in the proof.
    Rename the latter $r_c$.
  - Also state the $C^2$-norm convention. Any norm with $\lVert u\rVert_{C^2}\ge\max(\lVert u\rVert_\infty,\lVert\nabla u\rVert_\infty,\lVert\nabla^2u\rVert_\infty)$
    works, since the proof uses only these three bounds.
- **m2 (Theorem A, thin margin; no error).** The closing number is $C_1C_X\eta=0.984740<1$, with $C_1=0.2125$, $C_X=14.572547$ and $\eta=0.318$. It is rigorous, and it
  closes for common $\lambda_1=\lambda_2\le0.10145$.
  - Suggest printing the exact value. Outward rounding is harmless: with the proved $C_1\le0.2124057$ the value is $0.984303$.
  - The thinness is an artefact of loose constants. The true $C_1$ is $0.19947$, and the sharp per-degree Lemma X constant is $2\pi$ (numerical, $l\le6000$).
    With both, the product would be about $0.40$.
- **m3 (notation clashes).**
  - $C_1$ is the Lemma 3.1 constant and also a different constant in the proof of Theorem B (line 326).
  - $z_*$ is the deviation point in the proofs of Theorems B and B′, and also the fold height in Theorem C.
  - Rename one of each pair.
- **m4 (§7, line 291; Lemma 7.1; Theorem B, lines 312–318).** "Let $R$ be even, positive and Lipschitz on $(-s_1,s_1)$; this covers all convex bodies of
  revolution" is not literally true for $s_1=1$.
  - Counterexample: for the double cone $\{|x_3|\le h(1-|x'|)\}$, near the pole $R(z)\approx h-h^2\sqrt{2(1-z)}$, so $R'$ is unbounded on $(-1,1)$.
  - The proofs use Lipschitz bounds only on $[0,z_1]$ with $z_1<s_1$ (Theorem B fixes $z_1$, and Lemma 7.1 uses $R|_{[0,z]}$). So the fix is to replace
    "Lipschitz on $(-s_1,s_1)$" by "locally Lipschitz on $(-s_1,s_1)$" in line 291, in Lemma 7.1 and in Theorem B.
  - The claim is then correct as stated. $\rho_K$ is Lipschitz on $S^2$ when $o\in\operatorname{int}K$, and $z=\cos\varphi$ is a diffeomorphism away from the poles.
    The conclusion $R\equiv R(0)$ on $(-1,1)$ extends to $\pm1$ by continuity.
  - Theorem C is unaffected, because its $R$ is Lipschitz on $[-1,1]$.
- **m5 (Theorem C proof, lines 352–357).** Two routine steps should be written out; neither hides a gap.
  - (a) "Local existence is as before." On $[z_0,z_0+h]$ the map $p\mapsto\Phi_+\big(z,R(z_0)+\int_{z_0}^zp,\,E_{\rm past}(z)+E_{\rm new}[p](z)\big)$ is a contraction in
    $L^\infty$ for $h\le h_0$. This is because $E_{\rm new}$ is $O(h)$-Lipschitz in $p$, and $1-2zE/R\ge\frac12$ keeps $\Phi_+$ smooth.
    Here $h_0$ depends only on the a priori bounds, which is what gives continuation to $z=1$.
  - (b) The a priori bound. Write $|E|\le C_f(P)\varepsilon+C_sK^2\varepsilon^2$. Fix $K=8C_f(P)$, then take $\varepsilon_0\le C_f/(C_sK^2)$.
    This gives $|E|\le2C_f\varepsilon$ and $|R'|\le4C_f\varepsilon=K\varepsilon/2$, so the order of the choices is explicit.
    (The text's "$C(P)$ independent of $K$" silently absorbs the $K^2\varepsilon^2$ term.)
- **m6 (§10.4).**
  - `harmonic_search.py` line 120 accepts convexity margin $\ge-10^{-2}$ as feasible.
  - The margins printed as "0.00" in the table are $-0.000$ or $-0.001$ in `search_L*.out`.
  - This is harmless for evidence, but the tolerance should be stated.
- **m7 (§3 Remark (ii)).** "So no $C^{1,\alpha}$ version, $\alpha<1$, follows from this perturbation argument" is a heuristic reading of the §10.2
  numerics, not a proof. Tag it [numerical/heuristic].
- **m8 (§7.4(a), HNRZ credit).** No change needed.
  - The constructor reports both readings of the sources. The RYZ survey (§3) and Gardner's update say HNRZ settled uniqueness for $C^1$ star bodies of
    revolution, while Yaskin 2010 (§1) describes the ball case.
  - If only the ball case is in HNRZ, Theorem B′ is more novel than claimed.
- **m9 (§8, A9).** The label is correct.
  - Our reading of Yaskin, JMAA 371 (2010), §2 Case 1, supports the stated condition. $Q$ enters only through one analytic formula valid on both sides
    of $\{\xi\perp u\}$, and Lemmas 2.1–2.2 concern $P$ only.
  - To upgrade A9 to [proved], reproduce Case 1 with $Q=B$ in the note (about one page).

## Item-by-item record

### 1. §1 formulas — VALID
- **Lemma 1.1.**
  - $G=\sqrt{(1+a)^2+b^2}-(1+a)=b^2/(S+1+a)\ge0$ by rationalization.
  - $\int_{C_u}(1+f)=2\pi+Rf$.
  - Hence $\mathrm{per}=2\pi+Rf+N(f)$, $N\ge0$, and $Rf=-N(f)\le0$ when $\mathrm{per}\equiv2\pi$.
- **Lemma 1.2.**
  - Re-derived $A_a=-b/(S(S+1+a))$ and $A_b=(1+a)/(S(S+1+a))$, using $(S+1+a)-b^2/S=(1+a)(S+1+a)/S$.
  - Hence $\frac{d}{dt}A=(-f_t^2+(1+f)f_{tt})/(S(S+1+f))$, and integration by parts on the closed curve gives $m$.
- **Lemma 1.3.**
  - $\frac{d}{ds}\int L=\int(\rho h+\rho_th_t)/L$.
  - $(\rho_t/L)_t=\rho(\rho\rho_{tt}-\rho_t^2)/L^3$.
  - Hence the weight is $\rho(\rho^2+2\rho_t^2-\rho\rho_{tt})/L^3=\rho\kappa$, and $\Phi$ is as stated.
  - Integrating in $s$ along $\rho_s=\rho_2+sg$ (positive, $C^2$) gives $\mathrm{per}_1-\mathrm{per}_2=I[Wg]=Rg+I[Vg]$, exactly and with no derivative of $g$.
  - $C^2$ of $\rho_1$ and $\rho_2$ suffices. $\Phi(a,0,0)=1$.
  - Numerically (`h2`, E1), the identity holds to $2.8$–$3.6\times10^{-15}$ for polynomial bodies with $\lambda_2$ up to $0.1$.
- **Not audited:** Lemma 1.4, which is not used by Theorems A–C.
- **Remark 1.5:** the gauge-path weight $\tilde W=\int_0^1\rho_s^3\kappa_s\,ds/(\rho_1\rho_2)$ was re-derived by the chain rule ($d\rho_s/ds=\rho_s^2g/(\rho_1\rho_2)$), and
  "convex iff all central sections convex" holds, since any two points and $o$ lie in a central plane.

### 2. §2 Lemma X — VALID
- **Geometry.**
  - $g\mapsto(ge_1,ge_2)$ identifies $SO(3)$ with $SS^2$, and Haar measure with normalized Liouville measure.
  - Right multiplication by $R_z(t)$ gives $(\gamma_u(t),\dot\gamma_u(t))$, with $u=ge_3$ fixed.
  - Right multiplication by $R_x(\psi)$ fixes $ge_1=\theta$ and rotates $\tau$ toward $u$.
  - Hence $\partial_\psi$ is the fibre derivative, and $\partial_\psi(Vg)=(\partial_\psi V)g$ because $g=g(\theta)$.
  - $\partial_\psi\nabla\rho(\tau)=\nabla\rho(u)$ and $\partial_\psi\nabla^2\rho(\tau,\tau)=2\nabla^2\rho(\tau,u)$, so no $\theta$-derivative appears.
- **Action of $I$.**
  - The spaces $\mathcal F_{l,q}$ (right $J_x$-weight $q$) are mapped into $H_l$ with factor $2\pi c_{l,q}$, $c_{l,q}=\langle e^{(1)}_q,e^{(3)}_0\rangle$.
    This is because averaging over right $R_z$-translations is the projection onto $J_z$-weight 0, and the target function is right $R_z$-invariant.
  - Exactly the modes with $l-q$ even survive.
  - Schur orthogonality gives equal norms $|w|/\sqrt{2l+1}$ on $SO(3)$ and on $S^2$.
- **Multipliers.** $|c_{l,q}|^2=d^l_{q0}(\pi/2)^2=\beta_a\beta_b$, checked against two independent sources (`h1` (a)):
  - scipy spherical harmonics, $l\le60$: agreement to $1.0\times10^{-14}$;
  - exact sympy Wigner $d$, $l\le8$: agreement to $6.7\times10^{-16}$.
- **Bound $(l+1)|c_{l,q}|^2\le\frac4\pi\sqrt{1+|q|}$.**
  - Re-derived step by step, including $(l+1)\le2(2|q|+2n+\frac12)$ and $|q|+2n+1\le(1+|q|)(4n+1)$.
  - Numerically the maximum ratio is $1.000$, at $(l,q)=(0,0)$, over $l\le6000$.
  - For large $|q|$ the ratio is about $0.44$, so the order $|q|^{1/2}$ is real, as the constructor remarks.
- **Constant.**
  - $(1+l(l+1))^{1/2}\le l+1$, consistent with the $H^{1/2}$ norm of §1.
  - $\sum_{q\in\mathbb Z}(1+|q|)^{-3/2}=2\zeta(3/2)-1$.
  - $C_X^2=16\pi(2\zeta(3/2)-1)=212.35913$, so $C_X=14.572547$ (50 digits).
  - The general $s$ case: $\sum(1+|q|)^{1/2-2s}<\infty$ iff $s>3/4$.
- **Sharpness.**
  - The optimal per-degree constant is $C_l^2=4\pi^2(1+l(l+1))^{1/2}\sum_q|c_{l,q}|^2(1+|q|)^{-2}$, by the Cauchy–Schwarz equality case.
  - Its supremum is $2\pi$, attained at $l=0$; $C_l\to6.07$ for large $l$ (numerical, $l\le6000$).
  - So $C_X$ is loose by a factor of $2.32$.
  - An adversarial high-fibre-frequency family, $F=g(\theta)\langle\tau,b\times\theta\rangle^{2n}$ with $n\le24$, gives ratios $\le6.28$ (`h2`, E5).

### 3. §3 Theorem A and corollaries — VALID WITH FIXES (m1, m3; m2 is a remark)
- **Lemma 3.1.**
  - $\beta_j\ge(\pi(j+\frac12))^{-1/2}$.
  - $(1+k(k+1))/(k+1)^2=1-k/(k+1)^2\ge7/9$ for $k\ge2$.
  - Hence $C_1\le\big(2\sqrt{2\pi}(7/9)^{1/4}\big)^{-1}=0.2124057$; the $k=0$ value is $1/2\pi$.
  - True supremum: $0.19947$, which is the limit $1/(2\sqrt{2\pi})$.
- **Lemma 3.2.**
  - $\varphi_\beta=\beta(1-2\beta^2+3\gamma)/(1+\beta^2)^{5/2}$ and $\varphi_\gamma=-(1+\beta^2)^{-3/2}$.
  - $0\le1+2x-(1+x)^{3/2}\le x/2$ on $[0,1]$.
  - Along the path, $\rho_s\ge m$, $|\beta|\le\lambda_1$ and $|\gamma|\le\lambda_2$.
  - Hence $\lVert V\rVert_\infty\le\frac12\lambda_1^2+\lambda_2$ and $\lVert\partial_\psi V\rVert_\infty\le\lambda_1^2(1+3\lambda_2)+2\lambda_2$.
  - Numerically (`h2`) both bounds hold, and the bound on $V$ is nearly attained: $0.0983$ against $0.1008$.
  - The analytic $\partial_\psi V$ matches finite differences to $2\times10^{-11}$.
- **Theorem A.**
  - $\lVert g\rVert\le C_1\lVert Rg\rVert_{H^{1/2}}$, which needs $g$ even.
  - $Rg=\Delta\mathrm{per}-I[Vg]$.
  - Lemma X applies to $F=Vg$, since $V,\partial_\psi V\in C(SS^2)$ for $\rho_i\in C^2$, and $\lVert g\rVert_{L^2(\bar\mu)}=\lVert g\rVert_{L^2(\bar\sigma)}$.
  - Constants: $C_1C_X=3.0966663\le3.097$; $\eta(0.1,0.1)=0.318$; $C_1C_X\eta=0.98474<0.985$. The proof closes.
  - Observed stability ratios are $0.159$–$0.186$, below the proved bounds of $0.42$–$4.39$ (`h2`).
- **Corollary A.1.**
  - $c\ge2\pi\min\rho$, so $m=\min\rho$.
  - $0.09\le0.1\cdot0.91$.
  - Convexity: $\rho^2+2\rho_t^2-\rho\rho_{tt}\ge\rho(\rho-|\rho_{tt}|)>0$.
- **Corollary A.2** is immediate from Theorem A.
- **Corollary A.3** follows from standard Hölder interpolation on $S^2$.
- **Remark (i)** ($C^{1,1}$) is correctly labelled "modulo routine measure-theoretic details". It is used only in the conditional chain of §6.

### 4. §4 — VALID
- **Proposition 4.1.**
  - Lemma 1.1, rescaled, gives $\mathrm{per}=2\pi r_j+t^jR\rho_j+o(t^j)$, using the $C^1$ remainder for $N=O(\lVert f_t\rVert^2)$.
  - $P_k(0)\ne0$ for even $k$, so $R$ is injective on even functions.
- **Proposition 4.2.** The parameter set where $\rho_t$ is constant is closed. It is open because $C^2$-continuity gives $\lVert\rho_t/r-1\rVert_{C^2}\le0.09$ near $t_0$,
  and then Corollary A.1 applies.
- **Rusu 2008, Theorem 7** was checked verbatim in the thesis. It covers $C^1$-analytic one-parameter families through the ball, for $k$-dimensional
  sections. Its abstract says this is "far short" of the conjecture. The citation is accurate.

### 5. §5 — VALID
- $\lVert f'\rVert_\infty\le\sqrt{d_L}\lVert f'\rVert$ by the addition theorem.
- Bernstein's inequality on great circles bounds $|\nabla f|$ and $\lVert\nabla^2f\rVert_{op}$, since every tangent direction is realized by a great circle.
- $\min\rho\ge0.46$ and $0.04<0.046$, so Corollary A.1 applies.
- $\delta_L\asymp L^{-3}$.

### 6. §7 Theorem B, Lemma 7.1, Theorem B′ — VALID WITH FIXES (m4)
- **Lemma 7.1.**
  - Abel's identity: $\int_w^z s\,ds/\sqrt{(s^2-w^2)(z^2-s^2)}=\pi/2$.
  - $\partial_\xi[\xi/(S+R)]=1/(2S)$, from $\xi R'^2\sigma=(S-R)(S+R)$.
  - The boundary term vanishes at $w=z$.
  - $R'^2$ enters only as an $L^\infty$ weight, so the identity holds for (locally) Lipschitz $R$.
- **Converse of Lemma 7.1.**
  - If $G\equiv0$, the Abel transform of $s\,h(s)$ is constant and equals 0 at $z=0$, so $h\equiv0$ on $(0,s_1)$ by injectivity.
  - $\mathrm{per}(s)$ is continuous (dominated convergence after $z=s\sin t$), which gives $s=1$ when $s_1=1$.
- **Theorem B.**
  - The a.e. differentiation is valid at Lebesgue points of $R'^2$, because $M(w,z)\to\pi/(4R(z))$ as $w\to z$, uniformly for bounded $R'$.
  - $|\partial_zM|\le\frac{3\pi}{16}zR'^2/R^3\le\frac\pi4zR'^2/R^3$.
  - Case (ii): the bracket is $\ge c/2$.
  - Case (i): $R'(z_*)=0$ by $C^1$ (or by evenness at $0$).
  - Convex bodies satisfy (ii) with $c=1$, because the meridian height $zR$ is nondecreasing.
- **Theorem B′.**
  - The differentiated identity was re-derived term by term, including $(z/2)(R_2'^2/R_2-R_1'^2/R_1)=-zR_1'g'/R_2+\frac z2g'^2/R_2+\frac z2R_1'^2g/(R_1R_2)$.
  - The bracket tends to $(zR_1)'(z_*)/R_1(z_*)$.
  - "Strictly convex $C^1$ ⟹ $(zR)'\ne0$ on $[0,1)$" is correct. The tangent turns monotonically from vertical at the equator to horizontal at the pole, so
    a horizontal tangent below the pole forces a flat top.
- **HNRZ credit:** see m8.

### 7. Theorem C — VALID WITH FIXES (m5)
- **The two branches.** Setting $\frac{d}{dz}G=0$ and using $M(z,z)=\pi/(4R)$ gives $\frac z{2R}p^2+p+E=0$, hence $\Phi_\pm$.
- **The fold.**
  - $\Phi_-(z,1,0)=-2/z$, which lies within $2\varepsilon/z_*^2$ of $-2/z_*$ on the fold.
  - $(R,E)$ is $O(\varepsilon)$-Lipschitz in $p$, so the map is a self-map and a contraction of $\{\lVert p+2/z_*\rVert_\infty\le1\}$ for small $\varepsilon$.
- **A priori bound and continuation** to $z=1$: correct after m5.
- **Properties of $K_\varepsilon$.**
  - Regularity: $R$ is Lipschitz on $[-1,1]$, and $C^1$ except at $|z|\in\{z_*,z_*+\varepsilon\}$. It is smooth at the poles, since $u_3$ is smooth there.
  - Symmetry: $R$ is even, so $K_\varepsilon$ is origin-symmetric.
  - Non-convexity: $(zR)'\approx-R$ on the fold.
  - Size: $R\le1$ everywhere (Lemma 7.1 with $h=0$), so $K_\varepsilon\subset B$ at Hausdorff distance about $2\varepsilon/z_*$. That is, $C=C(z_*)$, and this
    constant must blow up as $z_*\to0$, as the statement allows.
  - Perimeters: $\mathrm{per}\equiv2\pi$ exactly, by the converse of Lemma 7.1.
- **Independent numerics** (`h3`, `h3b`). The scheme is an implicit trapezoid with fixed-point roots, and $\mathrm{per}(s)$ is computed by adaptive quadrature with
  breakpoints at the corner circles.
  - $z_*=0.5$, $\varepsilon=0.05$: $\max_s|\mathrm{per}-2\pi|=7.9\times10^{-5}$, $2.0\times10^{-5}$ and $5.0\times10^{-6}$ for $N=200$, $400$ and $800$ (second order).
  - $(z_*,\varepsilon)=(0.3,0.01)$, $(0.8,0.01)$, $(0.5,0.1)$ and $(0.5,0.002)$: errors $2\times10^{-8}$ to $1.2\times10^{-5}$.
  - Two folds: $7.6\times10^{-6}$.
  - Fold near the equator ($z_*=0.05$, slope $-40$): $8.9\times10^{-4}$, $3.4\times10^{-4}$ and $1.1\times10^{-4}$ with 8, 16 and 32 fold cells. $R(1)$ converges at
    second order.
  - The all-'+' control gives exactly the sphere.
  - $\sup|R-1|$ and $\min(zR)'$ agree with the constructor's table.

### 8. §8 — label appropriate (m9)

### 9. §10 and labels — VALID (m6, m7)
- All tables of §10.1–10.5 and the Theorem C table of §7 were cross-checked against `code_A/*.out`, and every number matches.
- `stability_check.py` uses the proved constants $C_1=0.2125$ and $C_X=14.573$.
- `fold_3d_check.py` measures polygonal lengths, so its $1/M$ convergence is as explained.

## N. Novelty assessment
**Sources checked.**
- Primary literature:
  - Rusu's 2008 thesis (Theorem 7 and abstract);
  - Gardner, *Geometric Tomography*, Problem 7.6 and the online Update V3.0 of 14 Sept 2026, which calls the problem "still open in all versions";
  - the RYZ survey (2013, §3);
  - Yaskin, JMAA 371 (2010);
  - Ryabogin–Yaskin, PAMS 2013;
  - ANRY23, "Analysis and geometry near the unit ball", which leaves even the Hausdorff-local question near $B$ open.
- Citing works (OpenAlex) of Yaskin 2010 (4 works), RY13 (8), RYZ (5) and ANRY23 (2). None treats perimeters of central sections near the ball, or
  bodies of revolution with constant perimeters. The nearest are Stephen (2022) on maximal perimeters of polytope sections and origin-symmetry, and
  Brazitikos–Liakopoulos (2022) on a surface-area slicing problem.
- arXiv API full-text queries:
  - "central sections" AND perimeter;
  - perimeters AND sections AND "convex bodies";
  - "spherical Radon transform" AND perimeter;
  - "Funk transform" AND nonlinear;
  - "star bodies" AND perimeters;
  - "bodies of revolution" AND perimeter AND sections;
  - "X-ray transform" AND "unit tangent bundle" AND sphere;
  - "spin-weighted" AND Funk.

  Only unrelated hits came back.
- OpenAlex keyword search: two 2026 Zenodo records on *maximal* (parallel-section) perimeters. They concern a different functional and do not overlap.
- Web search on smoothing of X-ray transforms on $SS^2$ or $SO(3)$ found only the classical half-derivative gain of the Funk transform on even functions
  (Strichartz 1981) and spin-weighted harmonics as Wigner functions.
- **Not accessible:**
  - the HNRZ preprint (unpublished);
  - the abstracts of two talks at AMS meeting #1042 (Middletown, CT, 12 Oct 2008): Ryabogin, "Is the ball the only body of revolution having the
    constant perimeter of all boundaries of central sections?" (1042-52-207), and Fu–Howard, "Determining centrally symmetric convex polyhedra by the
    perimeters of central sections" (1042-52-173);
  - a 2023 colloquium abstract by Alfonseca announcing "new results for bodies of revolution" (content unknown).

**Assessment.**
- **Theorem A** (with Corollaries A.1–A.3, Proposition 4.2 and Proposition 5.1): NEW AS FAR AS WE CAN TELL. It is the first local uniqueness theorem for
  individual bodies, as opposed to Rusu's analytic families. It is correctly framed as not touching the Hausdorff-local question or N114 itself.
- **Lemma X:** the multiplier computation is standard (Wigner $d$ at $\pi/2$). The fibre-derivative estimate with an explicit constant is NEW AS FAR AS WE
  CAN TELL. An expert would likely call it routine: it is an averaging-lemma analogue on $SO(3)$.
- **Lemmas 1.2 and 1.3:** elementary. The first variation is classical, as stated.
- **Theorem B:**
  - $C^1$ global case: KNOWN (HNRZ, as reported).
  - Convex bodies without smoothness, and the zone-local form: NEW AS FAR AS WE CAN TELL, with the caveat that the inaccessible 2008 talk or the HNRZ
    preprint may contain the convex case.
- **Theorem B′:** correctly labelled. The statement is weaker than what HNRZ reportedly proved.
- **Theorem C:** NEW AS FAR AS WE CAN TELL, and the most consequential item. It shows that the Hausdorff-local question is false for Lipschitz star
  bodies, so any proof must use convexity. Caveat: the HNRZ preprint might discuss the necessity of $C^1$.
- **A9:** conditional. The Fu–Howard talk is a lead on polyhedra, but it concerns pairs of polyhedra, not a polyhedron against the ball.

N114 remains open. The constructor says so, and nothing in `constructor_A.md` claims otherwise.
