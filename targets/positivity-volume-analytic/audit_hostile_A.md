Curated by Paata Ivanisvili

# Hostile audit A of target `positivity-volume-analytic` (N084(b), N084(a), N227)

- **Audited file:** `constructor_A.md`, md5 `ae44d50b8dc8032cd8b16cd833dbe4e1` (checked at the start, 15:29 PT, and again at the end; it did not change).
- **Times (PT, Monday 21 December 2026):** start 15:29; first version 15:35; this version: see the last line.
- **Not opened:** the blind reconstruction of this target.
- **Result in one sentence:** I tried to break every step and found no mathematical error; all theorems are correct as stated; the fixes concern one citation, missing related results and credit.

## 1. Verdicts

| claim | verdict | novelty |
|---|---|---|
| Lemma 1 (almost monotone frequency) | VALID | standard (Almgren, Garofalo–Lin); written out here |
| Lemmas 2–4 (one variable) | VALID | Lemma 3 = mechanism of [W, Lemma 2.1]; Lemma 4 replaces a citation of [DF, Prop. 5.11] |
| Lemma 5, Proposition 6 | VALID | Prop. 6 for harmonic functions in ℝⁿ: [W, Prop. 6.5]; for variable coefficients new as far as we can tell |
| Theorem 0 (metrics close to the Euclidean one) | VALID | NEW AS FAR AS WE CAN TELL (scheme of [W]) |
| **Theorem 1 (eigenfunctions, real-analytic metrics)** | **VALID** (fix F1: exact form of the quoted doubling estimate) | **NEW AS FAR AS WE CAN TELL** |
| Theorem 2 (harmonic functions) | VALID | claimed in [W, Thm. 1.6] (unrefereed); priority there |
| Theorem 3 (N227), lower bound | VALID | immediate from [W, Thm. 1.6] if that is right; not stated there |
| Theorem 3, upper bound (exact order) | VALID | PARTLY KNOWN: example in [W, Prop. 6.6], truncation in [NPS, §6.1] |
| Theorem 4 on 𝕊ⁿ | VALID | NEW AS FAR AS WE CAN TELL, but an immediate transplantation ([NPS, §6.2]) of the Euclidean example |
| Appendix A (E3) | VALID | classical |

**Overall: VALID WITH FIXES** (F1–F5 below, all minor, none changes a proof).

## 2. Fixes (exact replacement text)

**F1 (§7, statement (D)).** The source has a restriction on the radius that the report does not mention. It is harmless. Replace the paragraph "(D) Doubling" by:

> **(D) Doubling** (Donnelly–Fefferman [DF, Theorem 4.2(ii)], for smooth compact connected $M$ of any dimension; quoted in [NPS, (1.6)]). There are $a_g,r_g>0$ with $\max_{B_g(p,2r)}|f|\le e^{a_g\sqrt\lambda}\max_{B_g(p,r)}|f|$ for all $p\in M$, $0<r\le r_g$, $\lambda\ge3$. (In [DF] the exponent is $C_9\sqrt\lambda+C_{10}$ and the radius is less than $a_6h$ with a fixed $h$; for $\lambda\ge3$ the constant $C_{10}$ is absorbed.) We require $\eta_0\le r_g$. In Step 2, (D) is used with the radii $\frac r2,r,2r,4r$, and $4r=\frac43r'\le\frac43\eta_0\lambda^{-1/2}<\eta_0\le r_g$.

**F2 (§9, "Bearing").** For real-analytic metrics and a fixed ball a stronger bound is known. The report does not say so, and a reader could take Theorem 1 for the first asymmetry result in the analytic case. After the sentence that ends "... is not controlled." insert:

> For a real-analytic metric and a *fixed* ball $D$ more is known: the ratio is bounded below by a positive constant for $\lambda\ge\Lambda(D)$ (Donnelly–Fefferman, [NPS, (1.3)]; cf. [DF, (7.9) and Corollary 7.10]). So the logarithm can matter only on balls whose radius tends to $0$. The content of Theorem 1 is the uniformity over all balls, in particular those of radius $\lesssim\lambda^{-1/2}$.

**F3 (§9, credit for [W]).** Replace "are in [W], and the priority is Wang's." by:

> are in version 2 of [W] (22 September 2026; Theorem 1.6, Proposition 6.6), and the priority is Wang's. Version 1 (10 September 2026, "A sharp lower bound for the nodal volume of harmonic functions") does not treat positivity sets; [W] credits the observation that the method applies to them to Greilhuber, Logunov and Sodin.

**F4 (§9, missing related results).** Add at the end of the paragraph "Credit":

> Related results that do not contain Theorem 1. Mangoubi [Man08, Theorem 1.2]: ratio $\ge c_g\lambda^{-(n-1)/2}$ for all smooth metrics. Mangoubi, *The volume of a local nodal domain*, J. Topol. Anal. 2 (2010), 259–275, Theorem 1.3: for real-analytic metrics and one component $\Omega$ of $\{f\ne0\}\cap B$ with $\Omega\cap\frac12B\ne\varnothing$, $|\Omega|/|B|\ge c_g(\sqrt\lambda\log\lambda)^{-(n-1)}$ if the radius is less than $\lambda^{-1/2}$. Charron–Mangoubi, *The inner radius of nodal domains in high dimensions*, Adv. Math. 452 (2024), 109787: for smooth metrics every nodal domain contains a ball of radius $c_g\lambda^{-1/2}(\log\lambda)^{-(n-2)/2}$ about a maximum point; improved in the unrefereed preprint arXiv:2608.01345 (Charron 2026).

**F5 (§12, proposed sheet text).** Replace it by `code_audit_A/n084_text.tex` (N084) and `code_audit_A/n227_text.tex` (N227). The proposed text omits F2 and F4, mentions part (a) only in the credit line, and does not draw the conclusion $\Phi_n(\beta)\asymp(\log\beta)^{1-n}$, which answers (a) as it is stated on the sheet.

## 3. Line-by-line check

Everything below was re-derived. Only points where something could go wrong are recorded.

**§2.** (g2) gives $h(\theta t)\theta=\theta$, so $h(0)=I$; also $h^{ij}\partial_i|x|\partial_j|x|=1$, so $|x|$ is the distance to $0$ and $h=dr^2+r^2b$, with $b(r,\theta)(v,v)=h_{ij}(r\theta)v_iv_j$ for $v\perp\theta$. Hence $|r\partial_rb|\le C\varepsilon_0r\,b$. (E1), (E2) are used only for $\Delta_h$, which has no zero order term, so constants are solutions and $m^+-w$ may be used in Harnack's inequality.

**Lemma 1 (attack point 4).** With $t=\log r$: $w_{tt}+(n-2)w_t+(\partial_t\log\sqrt b)w_t+\Delta_bw=0$. I recomputed $\mathcal D_t=\mathcal P-(n-2)\mathcal D+\mathcal R$ (exact), $(\mathcal P-\mathcal R)_t=-2(n-2)\mathcal P+O(\varepsilon)(\mathcal P+\mathcal R)$ (the error contains $\int w_t^2\partial_t\sqrt b$, $\partial_tb^{-1}$ and $2\int w_t^2\partial_t\log\sqrt b$, all fine), and
$(e^{(n-2)t}(\mathcal P-\mathcal R))_t=(-(n-2)+O(\varepsilon))\mathcal E_t$. Since $\mathcal E_t\ge0$ and $\varepsilon(t)$ is increasing, $\int_{-\infty}^t\varepsilon\mathcal E_s\,ds\le\varepsilon(t)\mathcal E(t)$. This is the point where a careless argument would give a non-uniform error; it is correct. The boundary terms at $-\infty$ vanish because $n\ge3$. $\mathcal D>0$ and $H>0$ by unique continuation and the maximum principle. The constant depends only on $n$. *Numerics* (`check_lemma1.py`, $n=3$, a metric with $b$ not conformal to the round metric): the first identity holds up to the discretization error; $|\mathcal P-\mathcal R+\mathcal D|\le1.4\,\varepsilon r^2\mathcal D$; $(\log\mathcal N)_t\ge-2.4\,\varepsilon r^2$.

**(3.1)–(3.3).** Correct; (E1) is applied in $B(x,r'-r)\subset B(0,r')$.

**Lemma 2.** (i) Harnack's constant on $|z|\le\frac12$ in the disc of radius $\frac34$ is $5$. (ii) $F/P$ is bounded by $e^{CK'}$ on $\partial\Omega_{3c/4}(I)$, where $|P|\ge(c/4)^m$, and at $t_1$ from below. The compactness in $t_1$ is legitimate. Correct.

**Lemma 3 (attack point 2).** Checked: (a) the hypotheses give $\sup_I|F|\ge e^{-K/40}$, so Lemma 2(ii) applies; (b) $K_k\to\infty$ is never used, so a bounded sequence $K_k$ is covered; (c) $\operatorname{Re}S_k=F_k'/(K_kF_k)$ on the real axis uses that $F_k'/F_k$ is real there; (d) $T_k$ is continuous on the *closed* rectangle, since the only poles of $S_k$ in the closed lower half-plane near $[-1,1]$ are the real zeros; (e) harmonic measure of a rectangle has an $L^1$ (even bounded) density, so weak-$*$ convergence of the boundary values suffices; (f) if $\alpha(t_0)=0$ the zero of $T$ has even order $\ge2$, which gives $|S(t_0-i\epsilon)|\ge c\epsilon^{-2}$ against $|S(t_0-i\epsilon)|\le\mu(Q)/\epsilon+C$; (g) $v(t-i0)=v(t)$ by monotone convergence, because all $\zeta^*$ have $\operatorname{Im}\ge0$ and the approach is from below; (h) $\int_Jv_k\to\int_Jv$ because $\zeta\mapsto\int_J\log|t-\zeta|dt$ is continuous. The contradiction is $-\frac1{40}\le c_0\le-\frac18$. Correct.

**Lemma 4.** $\log|1+\xi|\le\operatorname{Re}\xi+|\xi|^2$ holds for $|\xi|\le\frac12$ (the constant is $<0.8$). The comparison with $S_0(t-2i\varrho)$ is right: near zeros cost at most $\frac12$ each, far zeros at most $2\varrho^2|t-\zeta^*|^{-2}$. $U=\operatorname{Re}(e^{-i\pi/4}S_0^{1/2})$ is positive and harmonic, dominates its Poisson integral, and $|S_0(-i)|\le m$. Correct, with $N_0\le C(c)LA(1+\epsilon_3^{-1}+\epsilon_3^{-2})$. *Numerics* (`check_lemma34.py`): for seven zero configurations (clusters, a multiple zero, a Cantor set, zeros parallel to the axis) the quantiles of $\log(\sup_{|z-t|\le A/K}|F|/|F(t)|)$ stay bounded for $K=50,\dots,3200$.

**Lemma 5 (attack point 3).** Order of the constants: $\epsilon_2,\epsilon_3$ (from $\epsilon_5,n$), then $L=\max(12,C/\epsilon_2)$, $A=16nA_1$, then $N_0,K_0$ from Lemma 4. No circularity. The bad set of $(x,\theta)$ is Borel (the supremum is continuous in $(x,\theta)$), so Fubini applies. The cone over $\Theta_x$ has at least half the volume of $B(0,1)$, $|P_j|$ is bounded there by homogeneity, and the Remez constant is $(4n\cdot2)^j$. The domain of $W$ is respected: real points have norm at most $\frac32+\sqrt{\frac1{16}+\frac14}<2.1$. Correct.

**Proposition 6.** (5.3): $s+\delta t\ge0.9$, so the transversal term is at most $0.0035\,\delta$, and $-0.49/3+0.02<-\frac18$. (5.4): $11.74K+\log C_2\le12K$. Step 1: $\sqrt2\rho_1<\frac12c_2\rho$, and $\rho$, then $\theta_1$, are chosen after $C_6(n)$. Step 3: a zero in $B(x,r_1)$, then $|\tilde w(x)|\le C_Hm^+$ by Harnack's inequality for $m^+-\tilde w$ in $B(x,2r_1)$; the gradient bound uses $B(x,4r_1)$ and $N_1$. This replaces the mean value property used in [W, Lemma 6.2], which is not available for variable coefficients. Correct.

**Theorem 0 (attack point 5).** All radii used for (5.1) lie in $J_j$ ($4\delta+\theta_1\delta<5\delta$). (5.1) reduces to $\frac n2\log\frac1{\theta_1\delta}+C\le\theta_1K$, which is implied by $K\ge C_4(1+\log\frac1\delta)$. If $j$ is not good, then $\delta_j\le C_5(j+2)2^{-j}$ (distinguish $\delta_j\ge2^{-j}$ and $\delta_j<2^{-j}$). In Case A the set $\{\beta<2^{j_0}\}$ is an initial interval of $[1,2)$ of length $\ge\frac14$. Case B: at least $1-\frac14-\frac14$ remains; Hölder's inequality is used in the right direction. Correct.

**Theorem 2.** $B(0,2)$ corresponds to radius $\frac4{15}<\frac12$; $\mathcal N_u(0.6)\le C\log\frac{H_u(0.9)}{H_u(0.6)}\le C(1+\beta)$. Correct. **Theorem 3, lower bound.** Correct.

**§7 (attack point 1).** *Step 1.* The choice is $c_2'(n)$, then $\Lambda=40/c_2'$, then $\eta_0(M,g)$; no circularity, because (E3) for $\Delta_{g_r}+r^2\lambda$ is applied on $B(0,\Lambda)$ scaled to the unit ball, where the coefficients are holomorphic on $B_{\mathbb C}(0,2)$ and within $C_g\Lambda^2\eta_0^2$ of the constant ones. The two-constants step is right: $|x+\zeta y/|y||<30<40$. The conformal identity $\operatorname{div}(\varphi_1^2\nabla(F/\varphi_1))=0$ and $\psi^{n-2}=\varphi_1^2$ are right ($n\ge3$ is used). After composition with the scalar isometry, $h=\Phi^*\hat g$ satisfies $h(0)=I$ and Gauss' lemma, that is (g2); $h$ is within $\varepsilon_0$ of $\delta_{ij}$ on $B_{\mathbb C}(0,8)$ because $\Phi$ is $C^1$-close to the identity there. Uniformity in $p$ comes from compactness of the frame bundle.
*Step 2.* $M_w(4)\le2\max_{B_g(p,6r)}|f|$, $M_w(1)\ge\frac12\max_{B_g(p,r/2)}|f|$, and $12\le2^4$. *Step 3.* (F4) is the usual ground state argument. Case I covers all $\lambda\le\lambda_1$, because $R<\operatorname{inj}(M)$. If $f$ is not positive on $B_g(y,\frac R4)$, this ball contains a zero $p$ and $B_g(p,\frac R4)\subset D$. In Case II the balls $B_g(p_i,\sigma_1)$ are disjoint and lie in $D$. Balls on which $f$ does not vanish are covered by the first alternative of Case I; there are none in Case II. Correct for every radius below the injectivity radius.

**§8 (attack point 6).** The density of the projection of $\mathbb S^{n-2}$ is $c_n(1-\tau^2)^{(n-4)/2}$. For $n=3$ the singularities $(\cdot)^{-1/2}$ at the two corners are integrable, so Cauchy's theorem applies after removing small arcs. I recomputed the three sides for $n=3$ and $n\ge4$; the stated bounds hold (the true growth is at most $(1+|x|)^{\max(1,n-3)}$). The constants in the truncation are right: $1+e^2<9$, $e^{9R}=N^{9/10}$. $P_N$ has degree exactly $N$ for a suitable small multiple. Theorem 4: the transplantation formula was verified symbolically (`check_sphere.py`); $\log\lambda=2\log N+O(1)$; $f_\delta$ vanishes at the pole and changes sign there.

**Appendix A.** The recursion was recomputed, including the factor $4$ from $(1-\frac1{k+2})^{-(k+2)}\le4$, the total coefficient $\frac{4n^2C_G\varepsilon}{k+2}(kC_a+1)$ of $N_{k+1}$, and the three sums. $N_k<\infty$ is ensured by the preliminary dilation. Correct.

## 4. The exponent $n-1$: independent checks

*Why $n-1$.* A layer of width $\delta$ contributes $\delta^n$, not $\delta$: positivity may be confined to a tube about a radius. With $m\asymp\log N$ layers of width $1/m$ this gives $m\cdot m^{-n}=m^{1-n}$. In the example the tube has width $\asymp1/\log N$ and length $\asymp1$, so its volume is $\asymp(\log N)^{1-n}$.

*Direct integration* (`check_U.py`, `out_check_U.txt`; no contour deformation). $E$ is independent of the contour to $10^{-41}$ or better. For $n=3,4,5$, $x_1\le4$, $2\le|x'|\le12$: $|U|\le(1+|x|)$, while the integrand reaches $5\cdot10^{23}$. For $V=U(\cdot+Re_1)-U(Re_1)$ the relative volume of $\{V>0\}$ in $B(0,R)$ times $R^{n-1}$ is $0.17,0.31,0.41,0.51$ ($n=3$, $R=1.5,2,2.5,3$) and $0.16,0.32,0.53,0.68,0.79,1.01$ ($n=4$, $R=1.5,\dots,4$). It increases slowly to a finite limit (half of the tube $|x'|<\frac\pi2$, $x_1>0$, is positive; this predicts $0.93$ for $n=3$ and $1.64$ for $n=4$). Positivity was never found at $|x'|\ge\frac\pi2$.

*A linear program that does not use the paper's construction* (`lp_tube_hp.py`, multiprecision). Let $\rho_N(n)$ be the infimum of the radii of tubes about an axis outside which some harmonic polynomial of degree $\le N$ with $P(0)>0$ can be $\le0$ in the ball. Theorem 3 gives $\rho_N\ge c/\log N$, §8 gives $\rho_N\le C/\log N$.

| | N = 6 | 12 | 24 | 48 | 64 | 96 |
|---|---|---|---|---|---|---|
| $1/\rho_N$, $n=3$ | 1.97 | 3.06 | 3.58 | 3.79 | 3.86 | 3.98 |
| $1/\rho_N$, $n=4$ | 1.70 | 2.58 | 3.08 | 3.27 | 3.36 | not run |

(Error at most $0.03$ from the bisection.) The slope of $1/\rho_N$ against $\log N$ is $0.29$ for $n=3$ ($24\le N\le96$) and $0.29$ for $n=4$ ($24\le N\le64$). The function of §8, truncated at the best possible degree ($\log N=2R+\log R+O(1)$, tube radius $\frac\pi2$ before rescaling), predicts the limit slope $1/\pi\approx0.318$ in both dimensions, approached from below. So the data agree with a thinnest tube of radius $\asymp1/\log N$ in both dimensions, that is, of volume $\asymp(\log N)^{1-n}$. (Evidence for tubes only, not a proof; the range of $\log N$ is short.)

## 5. The preprint arXiv:2609.11444 [W], both versions, compared

There are two versions (v1: 10 September 2026; v2: 22 September 2026; no v3 on 21 December 2026).

- **v1** ("A sharp lower bound for the nodal volume of harmonic functions"): only $\mathcal H^{n-1}(\{u=0\}\cap2B)\ge c\,\mathcal N$. Nothing on positivity sets.
- **v2**: adds Theorem 1.6 = Theorem 6.1, $\mathcal H^n(\{u>0\}\cap\frac12B)\ge c_n(\log(1+\mathcal N(\frac12B)))^{1-n}$ for harmonic $u$ in $B\subset\mathbb R^n$, $u(p)=0$; this is Theorem 2 here. Proposition 6.6: sharpness for harmonic functions in $\mathbb R^n$, by the same function $U$ and the same contour as in §8 here.
- **Both versions** state: "No result for general variable-coefficient equations is asserted here." Eigenfunctions occur only in the historical introduction. **So Theorem 1, Theorem 0 and the sphere part of Theorem 4 are not covered.** Harmonic polynomials with $P(0)>0$ (N227) are not mentioned; the lower bound in Theorem 3 is a corollary of Theorem 1.6 by Chebyshev's inequality.

| step | [W], v2 | here |
|---|---|---|
| compactness lemma | Lemma 2.1, Cor. 2.2: $L^q$-smallness of $f'/(Tf)$ on an interval, zeros reflected, Cayley transform | Lemma 3: smallness off a set of small measure; same mechanism |
| large logarithmic gradient on a fixed proportion | two fractional moments and Hölder: Prop. 3.2 (needs Logunov's theorem, i.e. Nadirashvili's conjecture, and the classical upper bound for the nodal volume) and the lower bound in §4 (needs a trigonometric Remez inequality) | directly from Lemma 3 on parallel lines; no estimate of the nodal volume, so Logunov's theorem is not needed |
| bounded doubling at scale $1/K$ | [DF, Prop. 5.11] quoted through [LPS, Prop. C.1], two shifted grids | Lemmas 4 and 5, self-contained |
| from a zero to positivity | mean value property (Lemma 6.2) | Harnack's inequality; works for variable coefficients |
| layers | factor 10, stable balls of [LPS, Lemma 6.5] | factor 2, maximum point on the middle sphere |

Remark on a citation in [W]: [DF, Prop. 5.11] is stated for "a suitable cube $R$", [LPS, Prop. C.1] for every sub-cube of $\frac12Q_0$. I did not pursue this (re-centring should repair it). The proof audited here does not need it.

I did not audit [W] itself. The proofs of Theorems 2 and 3 here use no statement of [W].

## 6. Novelty: searches

*Opened and read for this audit:* [NPS] arXiv v2 (introduction, §§3, 6, 7); [DF] (scan of Invent. Math. 93: §§1, 3, 4, 5, 7); [W] v1, v2; [LPS] (statements); Mangoubi 2008 (Theorem 1.2); Mangoubi 2010 (§§1–4); Charron–Mangoubi 2024 (full); Charron 2026 (introduction); Georgiev 2016 (real-analytic case: inner radius $c/\lambda$; quotes Mangoubi's bound as the best asymmetry estimate); Georgiev–Mukherjee arXiv:1608.05344 (§4.3.3: the same; "it is believed that the sets of positivity and negativity should have volumes which are comparable up to a factor of $1/\lambda^\epsilon$"); Logunov–Malinnikova, *Review of Yau's conjecture* (§3.7 poses the question for harmonic functions in $\mathbb R^n$ and quotes only the planar answer); the variable-coefficient remark in arXiv:2612.11442 (critical sets, not positivity).

*Searched:* arXiv API (about 30 queries: local asymmetry, positivity set(s), sign distribution, doubling index, inner radius, nodal volume, eigenfunctions with real-analytic, harmonic polynomials with positive/volume, all in part restricted to September–December 2026); Semantic Scholar: works citing [NPS] (62), Mangoubi 2008 (54), Mangoubi 2010 (16), all titles; four web searches. The citation index OpenAlex was not available today (daily limit), and the query for works citing [W] was refused; the constructor reports 0.

*Result.* No bound better than $\lambda^{-(n-1)/2}$ for the ratio on all balls was found for $n\ge3$, for any class of metrics. **Theorem 1: NEW AS FAR AS WE CAN TELL**, and a specialist will see it as the extension of the scheme of [W] to real-analytic coefficients; the text for the sheet says so.

*Credits that the sheet must give:* question, reduction by a positive solution, function $E$, transplantation: [NPS]; doubling, quasi-symmetry on fixed balls in the analytic case, small-scale doubling: [DF]; frequency layers and stable growth: [LPS]; Theorem 2 with its sharpness and the whole scheme: [W] v2, with the acknowledgement to Greilhuber, Logunov and Sodin; previous bound: [Man08]; related: Mangoubi 2010, Charron–Mangoubi 2024.

## 7. What the results answer; recommended status

- **N084(a): SOLVED** (label "verified" once the blind reconstruction has confirmed Theorem 2 and the examples). The sheet asks for the order of $1/\Phi_n(\beta)$. Theorem 2 gives $\Phi_n(\beta)\ge c_n(\log(3+\beta))^{1-n}$. The polynomials $P_N^0$ with $N=\lfloor\beta/\log(2+\sqrt3)\rfloor$ have $\beta(\mathbb B,P_N^0)\le\beta$ and give $\Phi_n(\beta)\le C_n(\log\beta)^{1-n}$. So $1/\Phi_n(\beta)\asymp(\log\beta)^{n-1}$; "$\Phi_n\ge\beta^{-o(1)}$" is true and "$\Phi_n\gtrsim1/\log\beta$" is false for every $n\ge3$. Priority: Wang's unrefereed preprint; the literature status may stay UNCLEAR until it is refereed, the project status is independent of that.
- **N084(b): PARTIAL.** Solved for real-analytic metrics (lower bound on every ball, optimal for the class). The sheet asks about *smooth* closed manifolds; for these nothing better than $\lambda^{-(n-1)/2}$ is known to us. The logarithmic bounds for the inner radius (Charron–Mangoubi) do not help: they use $|f|\le1$ on half of each small ball around a maximum of a nodal domain, and for the positivity set the negative values are not under control.
- **N227: SOLVED, answer yes** for every $d>0$, with the exact order $m_N\asymp(\log N)^{-2}$, $N\ge2$ (same proviso and same remark on priority).
- **Sheet as a whole, N084:** partial (part (a) solved, part (b) solved in the analytic case).

Nothing is claimed beyond the proofs, once F2 is included. In particular the report says correctly that the radii in Theorem 4 are not controlled and that optimality is meant for the class, not for each manifold.

## 8. Sheet texts

`code_audit_A/n084_text.tex`, `code_audit_A/n227_text.tex`: status line, section "Our progress", bibliography entries, and the sentences of "Previous results" that must change. Both were compiled in copies of the sheets in /tmp (no errors, no overfull boxes; 5 and 4 pages). They must not be used before the blind reconstruction is in. The standard disclosure sentence and the audit record have to be added by the coordinator.

## 9. Not done

[GT] was not opened (Theorems 6.2, 8.17, 8.20, 9.11 are quoted from memory by the constructor; the statements used are the standard ones, and Theorem 6.2 is quoted for the same purpose in Charron–Mangoubi). [W] was compared, not audited. The numerics are evidence only.

Files: `code_audit_A/check_lemma1.py`, `check_lemma34.py`, `check_U.py`, `lp_tube_hp.py`, `check_sphere.py` and the outputs `out_*.txt`.

References: [NPS], [LPS], [DF], [W], [GT] as in the report; [Man08] D. Mangoubi, Comm. PDE 33 (2008), 1611–1621.

Last revision: 16:06 PT, 21 December 2026.
