STATUS (2026-12-10 16:31 PT): sixth pass VERIFIED (hostile F + blind F′, clean access): (OM_C) holds (Out_λ(U) ≤ C(1−λ)|U|, every body); for balls and cross-polytopes the
outside mass is exponentially small in n, so inf_n ε*(n,p,λ) > 0 for every λ ∈ (0,1] and p > 1 (question (a) for these bodies at every λ); every body: dimension-free for
λ close to 1 (p < p_F(λ)). Open: cubes at fixed λ < 1 and large p (ML_p); question (b). N029 PARTIAL (substantially stronger). See AUDIT.md.

STATUS (2026-12-10 07:38 PT): fourth pass VERIFIED (hostile D + blind D): Question (a) answered — for every p > 1, every dimension and every symmetric convex body,
‖M₁f‖_p ≥ (1 + c(p))‖f‖_p with c(p) > 0 independent of n (centred transport + Bourgain's dimension-free L² bound for centred maximal operators). Open: Question (b)
(λ < 1), sharp constants, (M1). N029 PARTIAL (substantially stronger). See AUDIT.md.

STATUS (2026-12-10 06:16 PT): third pass VERIFIED (hostile C + blind C): C^cov_n ≤ 1/κ_n < 2 for every n; dimension-free level-set inequality for M_λ over every
symmetric convex body ⟹ ε*_K(n,p,1) ≥ (p/(2(p−1)))^(1/p) − 1 for 1 < p < 2, all n, all K (Question (a) answered for p < 2); at p = 2, ≥ 1/(5(n+1)). Open: p ≥ 2,
sup_n C^cov_n < 2, sharp values. N029 PARTIAL (stronger). See AUDIT.md.

STATUS (2026-12-09 16:37 PT): VERIFIED (hostile + blind), second pass: the fractional tiling lemma with constant 1 is FALSE (exact certificate on a 128×128 square with two unit holes; all n ≥ 2); LSA_1 and the restricted inequality fail; constant 2^(n/2) holds (ε*_cube(2,p,1) > 0 for p < 2). Sharp value not refuted. See AUDIT.md.

STATUS (2026-12-09 13:51 PT): VERIFIED (hostile + blind) → N029 PARTIAL (modest): cubes — ε* ≤ (p/(p−1))^(1/p) − 1 in every dimension and non-increasing in n; sharp value in every dimension conditional on the fractional partition lemma (exact tilings fail: Trotter 1985 / Bennett–Sharpley problem); K-radial classes; balls — radial and slab families grow with n; small-λ bound (n−2)λ + O(n²λ²). See AUDIT.md.

# Target uncentered-maximal-dimension — dimension dependence of Lerner's lower bound for uncentered maximal operators over cubes and balls (N029 = P107-Q1)

Status (catalogue): STILL OPEN (`catalog/openness/A2_weights.md`, block P107-Q1; openness check 2026-12-06). Attack launched
2026-12-09. Claim tags: [proved] (pointer to a written proof in `constructor_A.md`), [conditional on X], [numerical] (evidence only),
[heuristic] (argument not complete), [failed], [open]. Novelty labels: KNOWN (citation) / NEW AS FAR AS WE CAN TELL (searches in
`constructor_A.md` §9). Nothing here is
audited yet; "[proved]" means "complete written proof, awaiting hostile audit and blind reconstruction".

## 1. Source (verbatim)
P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, IMRN 2017, no. 8, 2464–2479,
DOI 10.1093/imrn/rnw106, arXiv:1602.05895 (TeX: `data/src/P107/main.tex`), §1.1 "Centrally symmetric convex bodies", paragraph after
Theorem 1 and the remark on $M_0$, p. 2 of the arXiv PDF:

> Let us now make a few remarks about the nature of the constant $A(n,p,\lambda)$. Our proof yields $A(n,p,\lambda) = 1+\eps(n,p,\lambda)$,
> where $\eps(n,p,\lambda)$ decays exponentially with the dimension $n$. This dependence is a direct consequence of our use of the
> Besicovitch covering lemma, and we do not know what the true dependence should be. The constant $\eps(n,p,\lambda)$ must (in general)
> tend to zero as $\lambda\rightarrow 0$, but the dependence on $\lambda$ in our argument is essentially qualitative, as we rely on a
> compactness argument (Lemma 1 below).

## 2. Notation and precise statement
- $K\subset\mathbb R^n$ centrally symmetric convex body; $\mathcal K$ = all shifts and dilates of $K$; for $S\in\mathcal K$ and
  $\lambda\in[0,1]$, $\lambda S$ = homothetic copy of ratio $\lambda$ about the centre of $S$.
- $M_\lambda f(x)=\sup\{|S|^{-1}\int_S f:\ S\in\mathcal K,\ \lambda S\ni x\}$; $M_0$ centered, $M_1$ uncentered. Write $M_{\rm cube}$,
  $M_{\rm ball}$ for $M_1$ with $K=[-1,1]^n$, $K=B^n_2$; $M_S$ = strong maximal function (axis-parallel boxes).
- $\varepsilon^*(n,p,\lambda)$ = best constant in $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$ for all $0\le f\in L^p(\mathbb R^n)$.
  Equivalently $c_K(n,p,\lambda):=\inf_{f\ne0}\|M_\lambda f\|_p^p/\|f\|_p^p=(1+\varepsilon^*)^p$.
- For $f\ge0$: $R_p(f):=\|M_1f\|_p^p/\|f\|_p^p$ ("ratio").

**Question (a).** Order of $\varepsilon^*(n,p,1)$ as $n\to\infty$ for $K$ = cube and $K$ = ball: exponential decay, polynomial decay,
or a positive $n$-independent lower bound? **Question (b).** Quantitative behaviour of $\varepsilon^*(n,p,\lambda)$ as $\lambda\to0$.

Interpretation fixed here: $p\in(1,\infty)$ fixed, $n\to\infty$; "cube" = axis-parallel cubes (all cubes are affine images, so any
fixed orientation is equivalent); for (b) the cases $n=1,2$ (any $K$) and $K$ = ball, $n\ge3$.

## 3. Known results (verified in the sources)
- IJN Theorem 1 (§2, p. 4): $c_K(n,p,1)\ge1+\frac1{(p-1)B(n)}$, $B(n)$ = Besicovitch constant of $\mathcal K$; Füredi–Loeb give
  $(1.001)^n\le B(n)\le5^n$ for every symmetric body (IJN Appendix A). For $\lambda\in(0,1)$ a qualitative constant via the
  compactness Lemma 1 (§3).
- IJN Corollary 1: parallelepipeds (strong maximal function) $c\ge p/(p-1)$ in every dimension (Bellman function, §4; also by slicing:
  $M_Sf\ge$ the one-dimensional uncentered maximal function along each coordinate line, plus Lerner on $\mathbb R$).
- Lerner, J. Anal. Math. 112 (2010) §4: $n=1$, $\|Mf\|_p^p\ge\frac p{p-1}\|f\|_p^p$ via the rising sun lemma.
- This project (target `maximal-lower-bound`, verified; paper `paper/maximal-lower-bound`): $\inf\|M_Sf\|_p^p/\|f\|_p^p=\frac p{p-1}$
  for every $n$ (Swiss-cheese near-extremizers). Since $M_{\rm cube}\le M_S$: **$c_{\rm cube}(n,p,1)\le\frac p{p-1}$ for all $n$**, i.e.
  $\varepsilon^*_{\rm cube}(n,p,1)\le(\frac p{p-1})^{1/p}-1$ (the paper's Problem "Cubes and other convex bodies" asks whether equality
  holds, and notes that for the ball not even $c_{\rm ball}\le\frac p{p-1}$ is known).
- Centered operator: balls, $n\ge3$, $p>n/(n-2)$: fixed points $\min(1,|x|^{2-n})$ (IJN §1.1; Korry, Collect. Math. 52 (2001));
  endpoint $p=n/(n-2)$ also fails (openness check, P089-Q1). Zbarsky, J. Geom. Anal. 31 (2021), arXiv:1908.08487: centered
  inequality for $n=1,2$, all $p$, all $K$; Ivanisvili–Zbarsky, C. R. Math. 357 (2019): $n=1$, $(p/(2(p-1)))^{1/p}$; Pérez Lázaro,
  JMAA 486 (2020): $n=1$, all $p$, explicit. Hence for $n=1,2$: $\varepsilon^*(n,p,\lambda)\ge\varepsilon^*(n,p,0)>0$ uniformly in $\lambda$.
- Balls, $n\ge3$, $p>n/(n-2)$ (openness check): $M_\lambda f\le(1+\lambda)^nM_0f$, so $\varepsilon^*(n,p,\lambda)\le(1+\lambda)^n-1$.
- Later works, all with Besicovitch-type constants: Pan–Dong, arXiv:2210.00526 (metric measure spaces with the Besicovitch
  property); Lerner, Bull. LMS 58 (2026) e70419, arXiv:2601.19272 (restricted reverse weak type $C_n(\lambda)\ge1+\frac{1-\lambda}{B_n\lambda}$,
  local operator over cubes inside a fixed cube; $\lambda$ there is a level).
- Korenovskyy–Lerner–Stokolos, Proc. AMS 133 (2005) 1437–1440, DOI 10.1090/S0002-9939-04-07653-1, arXiv:math/0308211: the exact local
  rising sun lemma (disjoint subcubes with averages exactly $A$ covering $\{f>A\}$) fails for cubes in $\mathbb R^2$
  ($f=1-\chi_{[1/2,1]^2}$ on $[0,1]^2$, $A=7/8$), and holds for rectangles (generalised dyadic process).
- Reverse Hardy inequality for non-increasing $g\ge0$ on $(0,\infty)$: $\int(\frac1x\int_0^xg)^p\ge\frac p{p-1}\int g^p$, sharp
  (Renaud, Bull. Austral. Math. Soc. 34 (1986); Bergh–Burenkov–Persson, Acta Sci. Math. (Szeged) 59 (1994) 221–239).
- Upper-norm facts (not lower bounds, context only): uncentered ball operator has $L^p$ operator norm growing exponentially in $n$
  (test on ball indicators); Stein: centered ball operator dimension-free on $L^p$, $p>1$.

## 4. Case split / sub-questions
- (a-cube) Is $c_{\rm cube}(n,p,1)\ge1+c(p)$ uniformly in $n$? Conjecture (C-cube): $c_{\rm cube}(n,p,1)=\frac p{p-1}$ for all $n$.
- (a-ball) Is $c_{\rm ball}(n,p,1)$ bounded above as $n\to\infty$? Conjecture (C-ball): $c_{\rm ball}(n,p,1)\to\infty$.
- Natural classes: indicators (restricted type), $K$-radial functions, products, functions of few variables.
- (b) $\lambda\to0$: $n=1,2$ (uniform, KNOWN); balls $n\ge3$: $p>n/(n-2)$ (must $\to0$, rate?) and $p<n/(n-2)$ (tied to P089-Q1).

## 5. Forbidden / false routes
- Any argument through the Besicovitch covering lemma or Vitali-type selections with overlap $B(n)$: exponential by construction.
- "Exact fixed points" for $M_1$: none exist (a function with $f\ge\langle f\rangle_S$ on every $S$ is constant).
- Dyadic sub-operators: the dyadic maximal function has sharp constant $(\frac{2^{np}-1}{2^{np}-2^n})$, which tends to 1 (MNS; IJN Cor. 2),
  so $M_1\ge M_{\rm dyadic}$ cannot give dimension-free bounds.
- Centered-kernel minorants $M_1f\ge\sup_r K_r*f$ with radial $K_r$ (averaging the uncentered balls over directions): superharmonic
  functions are fixed points of such operators for $p>n/(n-2)$; the uncentered gain lies in the choice of direction.
- The one-sided corner-cube operator $M^{++}f(x)=\sup_s\langle f\rangle_{x+[0,s]^n}$ does **not** satisfy the rising-sun inequality
  $t|\{M^{++}f>t\}|\ge\int_{\{M^{++}f>t\}}f$ ($n=2$, $f=1_{[0,1]^2}$, $t\to1$; `constructor_A.md` §8).
- Exact local rising sun with cubes (averages exactly $t$, cubes inside a fixed cube): false (KLS 2005). Any level-set argument must
  use averages $\le t$ and the global family.

## 6. Claims ledger (all unaudited; proofs in `constructor_A.md`)
- U1 [proved; KNOWN in-project, monotonicity NEW AS FAR AS WE CAN TELL] $c_{\rm cube}(n+1,p)\le c_{\rm cube}(n,p)\le\frac p{p-1}$ (Prop. 2.1).
- L1 [proved conditional on FPL$_n$; NEW AS FAR AS WE CAN TELL] If every voxel set in $\mathbb R^n$ has a fractional partition by cubes
  contained in it and meeting its boundary, then $\int_{\{Mf>t\}}f\le t|\{Mf>t\}|$ for all $f$, hence $c_{\rm cube}(n,p)=\frac p{p-1}$ for every
  $p$ (Thm 3.3). Constant-$C$ version: $c_{\rm cube}\ge\frac p{(p-1)C}$, indicators $R_p\ge1+\frac{C^{-p}}{p-1}$.
- N4 [numerical] FPL holds (LP optimum $=|V|$ to $10^{-14}$) for all 453 tested voxel sets in $\mathbb R^2,\mathbb R^3$, and an exact
  partition (PL) was found in all 93 integer-program runs (exact certificates for those sets) (§6.4).
- L2 [proved; KNOWN ingredient] $K$-radial non-increasing $f$, any $K$: $R_p(f)\ge\frac p{p-1}$ (Prop. 4.1).
- L3 [proved] Balls, radial non-increasing $f$: $R_p(f)\ge2^{n/2-p}$ (Prop. 5.1).
- L4 [proved] Cubes, products: $R_p(g^{\otimes n})\ge\rho(g)^n$; cube indicator $\ge(\frac{p+3}{p+1})^n$ (Prop. 4.3). Cross-polytope
  indicator $\ge(1.31-o(1))^n$ [heuristic, Monte Carlo-confirmed threshold, §4.4].
- L5 [proved] Balls, slabs: $R_p\ge2^{-p}\sqrt{(n+2)/2}$; [numerical] $R_p/\sqrt{n+2}\to C(p)$, $C(2)=1.4065$ (§5.2, §6.2).
- N1–N3 [numerical] ball indicator $R_t\to\sqrt2$; no test family with ratio decaying in $n$; cube families never below the 1D values.
- Conjecture [open]: $c_{\rm ball}(n,p)\to\infty$.
- (b) [KNOWN] uniform in $\lambda$ for $n=1,2$; [proved] $1+\varepsilon^*(n,p,\lambda)\ge(\frac{1+\lambda}2)^n(1+\varepsilon^*(n,p,1))$;
  [proved; NEW AS FAR AS WE CAN TELL] balls, $n\ge3$, $p>\frac n{n-2}$: $\varepsilon^*(n,p,\lambda)\le\kappa_n(\lambda)-1=(n-2)\lambda+O(n^2\lambda^2)$ (Prop. 7.3).
- Smallest missing lemma: FPL$_n$ — `constructor_A.md` §10.

## 7. Attack plan (executed 2026-12-09) and next steps
1. Numerics first on structured families with exact reductions: ball basis on radial functions (lens volumes) and slabs (Beta
   marginal); cube basis on products, cube and cross-polytope indicators; look for ratio $\to1$ (none found).
2. Cubes: level-set route. Reduce $\frac p{p-1}$ to (LSA), then to a fractional partition lemma for voxel sets (finite LPs); test it by
   LP/MILP in $d=2,3$; locate the KLS obstruction (local, exact averages) and check that it does not apply.
3. Natural classes with dimension-free bounds ($K$-radial via reverse Hardy; fewer variables via projection).
4. Balls: lower bounds growing in $n$ for natural classes; formulate the growth conjecture.
5. (b): comparison $M_\lambda\ge(\frac{1+\lambda}2)^nM_1$; explicit upper bound via the Newtonian kernel.
Next steps: prove FPL$_2$ (planar voxel sets) by an explicit peeling construction — this alone would give $c_{\rm cube}(2,p)=\frac p{p-1}$;
then look for an inductive (in $n$) or probabilistic construction of fractional partitions; run larger LPs in $d=4,5$ to probe
dimension dependence; for balls, try to turn the local $e^{c\sqrt n}$ volume gain into a global bound for indicators.
