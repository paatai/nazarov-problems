# AUDIT — uncentered-maximal-dimension (P107-Q1 / N029, dimension dependence of A(n,p,λ) − 1)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 12:45 PT; `constructor_A.md`, 359 lines)
Question (a) NOT settled. [proved]: Prop. 2.1 (cubes: c_cube(n+1,p) ≤ c_cube(n,p) ≤ p/(p−1), c = (1+ε*)^p); Lemma 3.1 and Thm 3.3 (conditional on the fractional
partition lemma (FPL_(n,C)): ∫_(Mf>t) f ≤ C t |{Mf>t}| and ‖M_cube f‖_p^p ≥ p/((p−1)C) ‖f‖_p^p; FPL_n ⟹ ε*_cube = (p/(p−1))^(1/p) − 1 exactly for every n); Prop. 4.1
(K-radial non-increasing f: R_p ≥ p/(p−1)); Prop. 4.3 (products, cubes: R_p(g^⊗n) ≥ ρ(g)^n, ρ(1_[0,1]) = (p+3)/(p+1)); Props 5.1, 5.2 (balls: radial non-increasing
R_p ≥ 2^(n/2−p); slabs ≥ 2^(−p)√((n+2)/2)); Lemma 7.2 (M_λ ≥ ((1+λ)/2)^n M_1); Prop. 7.3 (balls, n ≥ 3, p > n/(n−2): ε*(n,p,λ) ≤ κ_n(λ) − 1 = (n−2)λ + O(n²λ²)).
[numerical]: FPL on 453 voxel sets (exact partitions in 93); no test function with ratio → 1; ball families grow (conjecture c_ball → ∞).

## Launched (2026-12-09 12:47 PT)
- Hostile audit A: bc-23652438… → `audit_hostile_A.md`.
- Blind reconstruction A, level 1 (R1 = Prop. 2.1, R2 = Lemma 3.1 + Thm 3.3, R3 = Prop. 4.1, R4 = Prop. 4.3, R5 = Props 5.1–5.2, R6 = Lemma 7.2, R7 = Prop. 7.3):
  bc-7d4e0c52… → `blind_reconstruction_A.md`.

## Blind reconstruction A (bc-7d4e0c52…), finished 2026-12-09 13:21 PT — recorded by the coordinator
R1–R7 reconstructed independently, none false, no extra hypothesis. R2 needs |∂{Mf>t}| = 0, true for all but countably many t, with a limit argument for the rest;
(FPL_(1,1)) holds. (FPL_(2,1)) plausible: all 846 voxel sets tested in ℝ² (and 8 in ℝ³) split exactly into boundary-touching squares/cubes (evidence only). Minor:
in R7 the term (n/2)λ^(n−2) is redundant; R5(b)'s constant is weak but correct.

## Hostile audit A (bc-23652438…), finished 2026-12-09 13:50 PT — recorded by the coordinator
No [proved] claim false; no fatal finding. VALID: Props 2.1, 4.1, 4.3, 5.1, 5.2, 7.3; Lemmas 3.1, 7.2; Thm 3.3 as an implication (conditional on FPL). VALID WITH
FIXES: Remark 2.1(ii) (m1), §5.2 limit formula (m5), §5.3 justification (m6), §7.2 threshold asides (m7), numerics labels and MILP exactness (m4, m9).
**Serious (S1, novelty/literature):** the partition lemma is the Bennett–Sharpley tiling problem (Bennett–Sharpley 1979, as recorded in Trotter, *Tiling bounded open
sets with squares that touch the boundary*, Ann. NY Acad. Sci. 440 (1985) 304–322, §4). Exact boundary-touching tilings (PL) are FALSE in general: Trotter Thm 3 (a
square with two tiny holes — a voxel set after scaling) and Thm 6 (polycube balls, n ≥ 3); true for simply connected and annular planar sets (Thms 1–2) and for
boxes in every dimension (Thms 4–5). No [proved] statement uses (PL); the fractional (FPL) survives (fractional covers have no fault lines; cubes may cross small
holes); 134 new adversarial sets (holes, Swiss cheese, Sierpiński carpet, 3D/4D, scaled-down Trotter sets) never broke FPL. Fixes: credit the reduction
"boundary-touching tilings ⟹ sharp level-set inequality" as KNOWN IN SUBSTANCE; state that (PL) is false (Trotter); evidence only at the tested scales.
Novelty: c_cube(n,p) ≤ p/(p−1) KNOWN IN SUBSTANCE (M_cube ≤ M_S and the in-project N024; not found as a published statement); Prop. 2.1 monotonicity NEW AS FAR AS
WE CAN TELL; Lemma 3.1 KNOWN; Thm 3.3 KNOWN IN SUBSTANCE, with the fractional relaxation (FPL_C), the voxel/LP formulation and the proof NEW AS FAR AS WE CAN TELL;
(FPL) NEW and OPEN; Prop. 4.1 application NEW (reverse Hardy known); Prop. 4.3 exact ρ new (growth folklore); Props 5.1, 5.2, §5.3 NEW AS FAR AS WE CAN TELL; Lemma 7.2
KNOWN IN SUBSTANCE; Prop. 7.3 NEW AS FAR AS WE CAN TELL. The restricted inequality |{M_cube 1_E > t}| ≥ |E|/t (constant 1) was not found in the literature.

## Coordinator's verdict (2026-12-09 13:51 PT)
**VERIFIED (hostile audit + blind reconstruction, level 1):**
- cubes: c_cube(n+1,p) ≤ c_cube(n,p) ≤ p/(p−1), so ε*_cube(n,p,1) ≤ (p/(p−1))^(1/p) − 1 in every dimension — no growth, monotone in n (the upper bound known in
  substance; monotonicity new);
- conditional sharp answer for cubes: if every voxel set admits a fractional cover by cubes meeting its complement with total mass ≤ (C+η)|V| (FPL_(n,C)), then
  ‖M_cube f‖_p^p ≥ p/((p−1)C)‖f‖_p^p; with C = 1, ε*_cube(n,p,1) = (p/(p−1))^(1/p) − 1 for every n (reduction known in substance via the Bennett–Sharpley problem;
  the fractional relaxation is new; exact tilings fail by Trotter 1985, the fractional version is OPEN);
- for every symmetric body K, K-radial non-increasing functions have ratio ≥ p/(p−1);
- balls: radial non-increasing functions have ratio ≥ 2^(n/2−p), slabs ≥ 2^(−p)√((n+2)/2) — every tested ball family grows with n (conjecture c_ball → ∞);
- λ → 0: M_λ ≥ ((1+λ)/2)^n M_1; balls, n ≥ 3, p > n/(n−2): ε*(n,p,λ) ≤ (n−2)λ + O(n²λ²) (new; the term (n/2)λ^(n−2) is redundant).
Apply S1 and m1–m10. **N029 → PARTIAL (modest).** Question (a) remains open (cubes: the fractional partition lemma; balls: conjectured growth), and (b) is open below
the fixed-point range. Paper: `paper/uncentered-maximal-dimension/` (version 1).

## Second pass (constructor B, finished 2026-12-09 16:00 PT; `constructor_B.md`, 485 lines)
Target: the fractional tiling lemma (FPL). Claims: Lemmas B1–B4 (crossing cubes useless in the limit η → 0; certificates; a finite exact check in the plane;
cell-averaged relaxation); **Thm B5** (FPL_(2,1) is false: V_* = [0,128]² minus the open unit squares (55,56)×(63,64) and (72,73)×(63,64) has an exact integer inside
certificate w with ∫_Q w ≤ |Q| for every closed square Q ⊂ V̄_* touching ∂V_*, ∫w = |V_*| + 2.8785); Lemmas B6–B9 (tensorization, slicing, crossing certificate ⟹
LSA_1 fails, existence of crossing certificates); **Cor. B10** (LSA_1 false in every n ≥ 2; explicit crossing certificate f with ∫f = |V_*| + 0.2382); **Cor. B11**
(|{M1_E > t}| ≥ |E|/t false for t ≤ 3/4 in every n ≥ 2; Lerner's C_n(λ) < 1/λ); **Prop. B12** (FPL_(n,2^(n/2)): C = 2 in the plane, ε*_cube(2,p,1) > 0 for p < 2,
C_n(λ) ≥ 1/(2^(n/2)λ)). The conjectured sharp value is not refuted. Missing: a dimension-free covering constant.
- Hostile audit B (bc-cd3c9e9b…, `audit_hostile_B.md`), finished 2026-12-09 16:34 PT: **VALID WITH FIXES**, no fatal or serious finding (10 minor, each with an
  exact fix; e.g. the B6 prism threshold is 0.012% too small). VALID: Thm B5, the crossing certificate, B2, B4, B8, B10, B11, B12; VALID WITH FIXES: B1, B3, B6, B7, B9.
  Independent exact checker (no shared code with `code_B/`): zero violations in both certificates; both checkers catch one-cell perturbations of size 10⁻⁸; the
  crossing certificate alone gives C ≥ 1 + 1.45·10⁻⁵ without B1. Novelty: B5, B10, B11, B12 NEW AS FAR AS WE CAN TELL; the duality lemmas KNOWN IN SUBSTANCE.
- Blind reconstruction B (bc-83df9601…, `blind_reconstruction_B.md`), finished 2026-12-09 16:36 PT: all six claims reconstructed, none false. Own exact checker
  (integers and fractions only): R2 — 65,528 square families plus 32,503 integer squares, max ∫_Q w − |Q| = −8.23·10⁻⁷, ∫w = |V_*| + 2.878480911; R4 — 52,288,872
  families (835,936 crossing a hole, 51,387,408 leaving [0,128]²), max excess −4.92·10⁻⁷, ∫f = |V_*| + 0.238213539; sides < 1 pass (cells touching ∂V or a hole have
  w ≤ 1 − 2⁻²⁰). R1 ((a) needs w bounded, true here), R3, R6 proved; R5 proved for t ≤ 0.7506.

## Coordinator's verdict, second pass (2026-12-09 16:37 PT)
**VERIFIED (hostile audit + blind reconstruction, three independent exact checkers):** the fractional tiling lemma with constant 1 is **false**: the voxel set V_*
(a 128×128 square with two unit holes 16 apart) is not 1-coverable (exact integer certificate, excess 2.8785), and FPL_(n,1) fails in every dimension n ≥ 2 (products,
slicing; a polycube ball in ℝ³); the level-set inequality ∫_(Mf>t) f ≤ t|{Mf>t}| fails for the uncentered cube maximal function in every n ≥ 2 (explicit f), and so
does the restricted inequality |{M1_E > t}| ≥ |E|/t for every t ≤ 0.75 (hence Lerner's local constant satisfies C_n(λ) < 1/λ for n ≥ 2, λ ≤ 3/4); positively, every
open set has a cover by cubes not contained in it of total measure ≤ 2^(n/2)|U|, so ‖M_cube f‖_p^p ≥ p/((p−1)2^(n/2))‖f‖_p^p, ε*_cube(2,p,1) ≥ (p/(2(p−1)))^(1/p) − 1 > 0 for
1 < p < 2, and C_n(λ) ≥ 1/(2^(n/2)λ). NEW AS FAR AS WE CAN TELL (duality lemmas known in substance). The conjectured sharp value ε*_cube = (p/(p−1))^(1/p) − 1 is
**not** refuted; the level-set route to it is closed. Apply the hostile's ten minor fixes. **N029 stays PARTIAL; status upgraded to (stronger)**: the first-pass
open statement "FPL" is now settled negatively. Open: a dimension-free covering constant C (FPL_(n,C)), which would give a dimension-free bound for p < C/(C−1);
the true order of ε*(n,p,1) for cubes and balls. Paper 93 needs version 2 (its §4 states FPL as open).

## Third pass (constructor C, finished 2026-12-10 05:42 PT; `constructor_C.md`, 191 lines, md5 0d5a9221ccb4bf96434c02b44c407f9e) — UNAUDITED
Claims [proved, elementary, no computer]: **Theorem C1** (coverage of the continuous average of maximal centred cubes, ρ_U(y) = ∫_U 1_{B(c)}(y)|B(c)|⁻¹dc ≥ κ_n =
∫₀¹ nu^{n−1}/(1+u) du > 1/2 for every open U ⊊ ℝⁿ and y ∈ U; ray argument using only that δ is 1-Lipschitz; equality at a cube centre); **Corollary C2 (Whitney
discretisation): C^cov_n ≤ 1/κ_n < 2 for every n** (C^cov_2 ≤ 1.6295, C^cov_3 ≤ 1.7258; before: 2^{n/2}) — open problem 1 of the paper answered (bounded); **Theorem C3**
(every centrally symmetric convex body K, λ ∈ (0,1]: ∫_{M_λf>t} f ≤ t|{M_λf>t}|/γ_n(λ), γ_n(λ) > λ/(1+λ)); **Corollary C4: c_K(n,p,λ) ≥ γ_n(λ)p/(p−1); for λ = 1 and
1 < p < 2, ε*_K(n,p,1) > (p/(2(p−1)))^{1/p} − 1 > 0 in every dimension, every K (cubes and balls)** — would answer the source's Question (a) for 1 < p < 2 (positive
n-independent lower bound); indicators: R_p ≥ 1 + γ_n(λ)^p/(p−1) for all p; Prop. C5 (κ_n sharp for this kernel: cube minus 2n unit cells). [numerical] Monte Carlo
reproduces both equality cases. Open: (M1) sup_n C^cov_n < 2 (needs another kernel); (M2) a dimension-free IJN-type gain inequality for p ≥ 2. Quick novelty searches
found nothing (to be checked by the hostile audit).
Coordinator's first check (05:45 PT): the ray computation and the substitution u = λt/(1+λ−t) giving γ_n(λ) = ∫₀¹ nu^{n−1}λ/(λ+u) du were re-derived; admissibility
of S(c) (λS(c) meets the complement) and the layer-cake step checked. Hostile audit C and blind reconstruction C (level 1, `blind_statements_C.md`: R1–R5) launched.

## Blind reconstruction C (bc-662e8d55…, `blind_reconstruction_C.md`, md5 4538f37023ae27f2ab48510f7815a1ca), finished 2026-12-10 06:14 PT — recorded by the coordinator
Level 1 (`blind_statements_C.md`): **R1–R5 all PROVED; none false; no extra hypothesis.** R1 (polar coordinates about y and a one-dimensional lemma on each ray;
measurability, ∫ρ_U = |U|, cube-centre equality and an equality criterion); R2 (Whitney-type dyadic discretisation: C^cov_n ≤ 1/κ_n < 2, for every open set of finite
measure, not only voxel sets); R3 (bodies c + δ_K(c)K/λ; γ_n(λ) > λ/(1+λ) by a substitution); R4 ((a) layer cake, (b) Lebesgue density); R5 (every ray extremal,
ρ = κ_n exactly). Minor remarks: K symmetric (presumed by the definition of λS); sharper κ_n ≤ ½ + 1/(2(n+1)); ρ_U can be +∞ (e.g. on a half-space). Numerics
(evidence): ρ = κ_n to 1e−16 in the equality cases; a discretised planar cover of mass 1.85|V|.

## Hostile audit C (bc-f06536f7…, `audit_hostile_C.md`, md5 83e991638c5474126c16189b8c14aba1), finished 2026-12-10 06:14 PT — recorded by the coordinator
**C0–C3 VALID; C4, C5 VALID WITH FIXES; no fatal or serious gap.** C2: the Whitney construction holds and the paper's definition allows cubes leaving V; built
literally in code it covers every point at least once. C3: γ_n(λ) is sharp for this transport for every λ and body. Fixes: F1a (C5: one line showing g < 0 beyond
s₀ = (r − ½)/2, so s* = s₀); F1b (C5: V = union of the closed unit cells other than the 2n holes); F2 (C4 remark: at p = 2, C4 gives ε*(n,2,1) ≥ 1/(5(n+1)) for every
body — beating IJN for cubes for n ≥ 3 — and the bound is trivial only for fixed p > 2 and large n). Consistent with Theorem CE, Theorem G(b) and the failure of the
centred inequality for balls; adversarial tests in 2D/3D at λ = 1, ½, ¼ and discretised L^p ratios found nothing below the bounds. **Novelty: C1–C4 NEW AS FAR AS WE
CAN TELL** (works citing IJN, Lerner, Grafakos–Kinnunen, Melas, Aldaz, Pan–Dong, Zbarsky; arXiv and web searches: every reverse inequality found has constants like
2^(−n), 3^(−n) or Besicovitch-dependent); elementary, so possibly folklore.

## Coordinator's verdict, third pass (2026-12-10 06:16 PT)
**VERIFIED (hostile audit C: C0–C3 VALID, C4–C5 VALID WITH FIXES; blind reconstruction C, level 1: R1–R5 proved).** Verified by two passes: Theorem C1 (coverage
ρ_U ≥ κ_n of the continuous average of maximal centred cubes); **Corollary C2: C^cov_n ≤ 1/κ_n < 2 for every n (open problem 1 of the paper answered: the covering
constant is bounded in n)**; Theorem C3 (dimension-free level-set inequality: the integral of f over U = {M_λ f > t} is at most t|U|/γ_n(λ), every symmetric convex
body, λ ∈ (0,1]); **Corollary C4: c_K(n,p,λ) ≥ γ_n(λ)p/(p−1); for the uncentered operator (λ = 1) and 1 < p < 2, ε*_K(n,p,1) ≥ (p/(2(p−1)))^(1/p) − 1 > 0 in every
dimension, for every symmetric convex body (cubes and balls) — the source's Question (a) is answered for 1 < p < 2: ε* stays bounded below as n → ∞ (with the
earlier upper bound for cubes, ε*_cube ≍ 1 in n)**; at p = 2, ε*(n,2,1) ≥ 1/(5(n+1)) (polynomial instead of exponential decay); indicator bounds for all p; Prop. C5
(κ_n sharp for this kernel). Required fixes: hostile F1a, F1b, F2. Novelty: C1–C4 NEW AS FAR AS WE CAN TELL (possibly folklore). **N029 stays PARTIAL (stronger).**
Open: Question (a) for p ≥ 2 (at p = 2 between order 1/n and a constant; for p > 2 only IJN's exponentially small gain), (M1) sup_n C^cov_n < 2, the sharp value
(p/(p−1))^(1/p) − 1 for cubes, growth for balls, Question (b) below the fixed-point range. Paper version 3 writer launched.

## Fourth pass (constructor D, finished 2026-12-10 07:15 PT; `constructor_D.md`, 301 lines, md5 edcef88418de47e9986134fa973f82d8) — UNAUDITED
Target: Question (a) for p ≥ 2. Claims [proved, using one cited theorem: Bourgain 1986, dimension-free L² bound for centred maximal operators of symmetric convex
bodies]: **Lemma D1** (duality: the coverage ρ_U of the third-pass average satisfies ∫ρ_U^q ≤ A^q|U| when ‖M₀^K‖_{L^{q′}} ≤ A, since each S(c) is centred at c);
Proposition D2 (weak gain inequality at every level with an error ∝ |{Mf > t}|); Lemma D3 (levels); **Theorem D4: ‖M₁f‖_p^p ≥ (1 + κ_n²/(κ_n² + 16(p−1)²A_K²))‖f‖_p^p,
A_K = ‖M₀^K‖_{L²}; with A_K ≤ A₀ (Bourgain): ε*_K(n,p,1) ≥ 1/(66A₀²p³) for p ≥ 2, uniformly in n and K — Question (a) answered for EVERY p**; Theorem D4(s) (other
exponents); Proposition D6 (the coverage is unbounded: ½log(1/(y₁(1−y₁))) on slabs); Proposition D7 (two-sided coverage ⟹ (M2); the IJN mechanism). [numerical]
exact cube coverage n ≤ 40 (E[ρ²] ≈ 1.17, n-stable); 1D check of D2. Missing lemma (TSC_β) (two-sided coverage, β free of n) for the sharp (M2) and rate 1/(p−1).
Hostile audit D (with the Bourgain citation check and a novelty search) and blind reconstruction D (level 1, `blind_statements_D.md`: R1–R4) launched (07:19 PT).

## Blind reconstruction D (bc-196f13cf…, `blind_reconstruction_D.md`, md5 d493e6a8c6c1a2295b5b36756079a8f3), finished 2026-12-10 07:35 PT — recorded by the coordinator
Level 1 (`blind_statements_D.md`): **R1–R4 all PROVED; none false; no extra hypothesis.** R1 (each centred body's average ≤ M₀^K g at its centre; duality with
truncation: ‖ρ_U‖_q ≤ A|U|^{1/q}); **R2 with a better constant**: on U_λ = {M₁f > λ} every maximal centred body touches the complement, so its average ≤ λ; use ρ ≥ κ_n
where f > λ and R1 where f < λ, then layer cake in λ: X(X − 1) ≥ κ_n²/((p−1)²A_K²) — the write-up's 16 can be replaced by 1, c₀ = 1/4 works; Bourgain's theorem
checked (L² bound for the centred operator, constant independent of the dimension and the body; the isotropic normalisation costs nothing since the operator norm
is invariant under linear maps; only the exponent 2 is used, so the gain holds for every p > 1); R3 with C = 2; R4 by direct computation (quadrature in n = 2, 3
matches to 5·10⁻⁵).

## Hostile audit D (bc-7cfaced7…, `audit_hostile_D.md`, md5 dfa0a7519b6a8714ec2cf324c77b3a3a), finished 2026-12-10 07:35 PT — recorded by the coordinator
**No error found.** VALID: Lemma D1, Proposition D2 (re-derived; uses {Mf > t}; needs |∂U_t| = 0, failing only for countably many t), Lemma D3 (also a one-line Markov
proof), **Theorem D4 and Corollary D5 (constants recomputed)**, D4(s)/D5(s), D6, D7, D8; the constructor's numerics reproduce exactly. VALID WITH FIXES: the novelty
paragraph. Fixes: F1 (Lemma D1's duality is the classical Boman covering-lemma mechanism (Bojarski, LNM 1351, 1988; Aldaz, arXiv:1812.01876) — only its use on this
transport is new); F2 (optional: the Markov proof of D3); F3 (optional: corroborating references for Bourgain's theorem); F4 (1/(66A₀²p³) holds for all p > 1); F5 (a
redundant hypothesis in D7). Bourgain citation: Amer. J. Math. 108 (1986) 1467–1476 (preprint IHES/M/84/58): the constant is 'independent of B and the dimension n',
for the centred maximal operator over all dilates; no normalisation needed (the operator norm is invariant under linear maps); the Deleaval–Guédon–Maurey survey
(2018), Theorem 5.1, confirms it with a constant below 140. **Novelty: NEW AS FAR AS WE CAN TELL** (all works citing IJN (OpenAlex, Semantic Scholar, zbMATH), Pan–Dong,
Lerner 2026, arXiv and web searches give only Besicovitch-type constants). Numerics: Lemma D3 on random and adversarial cases (min ratio 0.79 vs 0.5); the 2D chain
with the exact coverage (ρ ≥ κ₂, ∫ρ²/|U| ≤ 1.26, D2 ratio ≥ 4.3). Most dangerous step: each S(c) both touches the complement of {Mf > t} (average ≤ t) and is centred at
c (centred maximal theorem applies) — both hold exactly.

## Coordinator's verdict, fourth pass (2026-12-10 07:38 PT)
**VERIFIED (hostile audit D: VALID, novelty paragraph WITH FIXES; blind reconstruction D, level 1: R1–R4 proved, R2 with a better constant).** Verified by two passes:
Lemma D1 (the coverage of the centred transport is controlled in L^q by the centred maximal operator; the Boman-type duality); Proposition D2, Lemma D3; **Theorem D4:
‖M₁f‖_p^p ≥ (1 + κ_n²/(κ_n² + 16(p−1)²A_K²))‖f‖_p^p (the blind: 16 may be replaced by 1), A_K = ‖M₀^K‖_{L²→L²}**; with Bourgain's theorem (A_K ≤ A₀ absolute, verified by
both passes), **Corollary D5: for every p > 1, every n and every centrally symmetric convex body K, c_K(n,p,1) ≥ 1 + 1/(1 + 64A₀²(p−1)²) and ε*_K(n,p,1) ≥ 1/(66A₀²p³)
— Question (a) of the source is answered: for the uncentered operator the gain is bounded below independently of the dimension, for every p and every body (cubes
and balls)**; D4(s)/D5(s); D6 (coverage unbounded on slabs); D7. Required fixes: hostile F1 (credit the Boman covering-lemma mechanism), F4, F5. Novelty: Theorem D4 /
Corollary D5 NEW AS FAR AS WE CAN TELL. **N029 stays PARTIAL (substantially stronger)**: Question (a) is answered; open: Question (b) (the dependence on λ; λ < 1 is
not reached by the method, which needs S ⊂ Ū), the sharp constants (e.g. whether ε*_cube = (p/(p−1))^{1/p} − 1), (M1), growth for balls. Paper version 4 writer launched.

## Fifth pass (constructor E, finished 2026-12-10 09:29 PT; `constructor_E.md`, md5 34cd4cb3d09c82270374aecc7ec50583) — UNAUDITED; no audit commissioned
Target: fixed λ ∈ (0,1), every p (Question (b) direction). **Not reached** (neither a dimension-free gain for all p nor a family with ε* → 0). Claimed [proved]: E1 (cubes:
c_cube(n,p,λ) is non-increasing in n and ≤ 1 + 2((1+λ)/2)^p/(p−1), so any dimension-free gain for cubes at fixed λ < 1 is exponentially small in p); E2 (balls: radial
non-increasing f have R ≥ 2^{−p}(1+λ²)^{n/2}; slabs and the centred fixed points also grow — route (B) through the fixed points is closed); E3 (M_λ1_Q ≤ (1+λ)/2 outside Q,
sharp: the levels [(1+λ)/2, 1) have no gain, so the fourth-pass per-level argument cannot be repaired); E6 (power tails: level-set inequalities alone give no gain); E7/E8
(two-level gain ⟹ R ≥ 1 + cθ^{p−1}/(p−1)); E9 (outside mass of the λ-transport ≤ (1−λ+λlog(2λ/(1+λ)))|U| on ℝ; for the cube exact, between ½(1−λ) and (3/2)(1−λ) in
every n). [conditional] E5 (a per-level outside-mass bound ⟹ R ≥ 1 + γ²/(γ² + 32(p−1)²A_K²)); E9(c) ((OM_C) ⟹ a dimension-free gain for p ≤ 1 + λ/(8C(1−λ²)), larger than
p < 1 + λ for λ near 1). Missing lemma (OM_C): ∫_{outside U} ρ_{U,K,λ} ≤ C(1−λ)|U| for all n, K, U (proved on ℝ and for the cube).
Coordinator's decision (2026-12-10 09:31 PT, owner directive): modest results that do not change the status of N029 (PARTIAL (substantially stronger)); recorded unaudited,
no audit commissioned now.

## Sixth pass (constructor F, finished 2026-12-10 13:23 PT; `constructor_F.md`, 391 lines, md5 1e9cbb1608bedfae15aef397704314db) — UNAUDITED
Target: fixed λ ∈ (0,1): the missing lemma (OM_C) and question (a). Claims [proved]: **Theorem F1 (outside mass): Out_λ(U) ≤ (1 − λⁿ)((1−μ)/(λ−μ))τ_K(μ)|U| for
0 ≤ μ < λ** (rays, a one-dimensional lemma on lines, Rademacher; τ_K the cap function of the cone measure); Corollary F1: **(OM_C) with C = 3** (every K, via Brunn:
Out_λ ≤ (1−λ)(1+2λ)|U| for λ ≥ ½), balls Out_λ ≤ ((2−λ)/λ)(1 − λ²/4)^{n/2}|U|, cross-polytopes exponentially small in n; Proposition F3 (the order 1 − λ is sharp:
cube in cube); **Theorem F2 (gain from an outside-mass bound): if Out_λ ≤ ω|U| for all U and ε = γ_n(λ)/(p−1) − ω > 0, then c_K ≥ 1 + min{1, ε²/(4A_K² + 2ωε)}**;
**Corollary F2′ (every body, dimension-free for p < p_F(λ) = 1 + λ/((1+λ)ω(λ)); beats p < 1 + λ for λ > 0.7808; p_F → ∞ as λ → 1)**; **Theorem F4 (question (a)
for balls and cross-polytopes: inf_n ε*(n,p,λ) > 0 for every λ ∈ (0,1] and p > 1** — Theorem F2 for n ≥ n₀(p,λ), IJN's Theorem 1 for n < n₀); cubes: Lemmas F5, F6,
Proposition F7 (two-level absorption at a fixed ratio is false). Open: cubes for fixed λ < 1 and p ≥ p_F(λ) (missing lemma ML_p). [numerical] Monte Carlo of Out_λ/|U|.
Hostile audit F (bc-9c80d777…) and blind reconstruction F (bc-f32bf4cf…; level 1, `blind_statements_F.md`: R1–R5; isolated packet /tmp/n029_blindF) launched (13:29 PT).

## Hostile audit F (bc-9c80d777…, `audit_hostile_F.md`, md5 1552366ec68cbe81e33c87c0de266d45), finished 2026-12-10 14:05 PT — recorded by the coordinator
**No fatal or serious error.** Lemma F1b VALID WITH FIXES (the inequality is correct and sharp for every μ; the attainment example fails for λ < ¼ — use [β−2ℓ, β]);
everything else VALID: F1a, F1c–F1f, **Theorem F1**, **Corollary F1 ((OM_C) with C = 3)**, F3, F2a, **Theorem F2**, **Corollary F2′**, **Theorem F4 (no decay in n for balls and
cross-polytopes, every λ ∈ (0,1], p > 1)**, F5–F7, (ML_p), the ledger. IJN's Theorem 1 holds for every symmetric convex body, every n, λ ∈ (0,1], p (its constant is not
explicit for λ < 1; its proof has a misprint and a measurability gap, both routine). Fixes (minor): F1b example; F4 Remark (2) — F4 is quantitative only for n ≥ n₀;
cosmetic (F5: E_t = Q; §0: (λ_p, 1]; F1a: (0, R]; §5.2 wording, define m(t)). Most dangerous step: the chain of Theorem F1 (rays → lines, b_θ = β_k − s → the 1D lemma →
Rademacher, h_K(−∇δ) ≤ 1 → caps; the factor 1 − λⁿ cancels exactly in Corollary F1(a)); numerically F1a(iii) is within a few percent of the true outside mass; every
link checks. Novelty: Theorem F1/Corollary F1 (C = 3), Theorem F4, Corollary F2′ NEW AS FAR AS WE CAN TELL (works citing IJN, arXiv, web). Awaiting blind F.

## Blind reconstruction F (bc-f32bf4cf…) — timed out (2026-12-10 16:26 PT) with no report; the backup blind F′ (bc-042b2da6…, same isolated packet, output
/tmp/n029_blindF/out2/) carries the level-1 reconstruction.

## Blind reconstruction F′ (bc-042b2da6…, `blind_reconstruction_F.md` (= out2/blind_reconstruction_F_prime.md), md5 4b5407f651ac1207ff277fb7cc069f3a), finished 2026-12-10 16:28 PT — recorded by the coordinator
Level 1 (`blind_statements_F.md`), from the isolated packet (clean access: only the eight packet files; one `ls` showed the name of the other reconstructor's
output folder, never opened): **R1–R5 all PROVED; no extra hypothesis.** Its own route: Lemma F (the flow along δ(w)θ preserves dc/δ(c); along a ray
(log Q)′ = −s, ∫Q = u*/δ(c), ∫Qs = 1) and Proposition O (Out_λ(U) ≤ (8/λ)τ_K(λ/4)|U|; for λ > 4/5, ≤ 6(1 − λⁿ)τ_K(β)|U| with β = 1 − 4(1−λ)/λ). R1 with C = 29
(Brunn–Minkowski: τ_K(β) ≤ 0.791(1 − β + 1/n)); R2 (ball: ω_n = (8/λ)e^{−nλ²/32}; B₁ⁿ: (8/λ)(e^{−nλ²/512} + e^{−0.19n}), via the exponential representation and
Chernoff); R3 (η = min{1, ε²/(8A_K²), ε/(2ω)}, from the level-set inequality and Hölder); R4 (n ≥ N(λ,p) by R2 + R3 + Bourgain; IJN Theorem 1 — checked for every
symmetric body and λ ∈ (0,1], with a harmless misprint and a repaired measurability step — for n < N); R5 (λ_p = max{½, 1 − 1/(174(p−1))}). Remark: cube in cube
gives Out_λ ≥ ½(1−λ)|U| in every dimension. Numerics (evidence): per-ray inequalities with minima 0.63, 0.54 against ¼; Monte Carlo outside mass → 0 for balls and
B₁ⁿ, flat for cubes.

## Coordinator's verdict, sixth pass (2026-12-10 16:31 PT)
**VERIFIED (hostile audit F: no fatal or serious error, fixes minor; blind reconstruction F′, level 1, clean access: R1–R5 proved).** Verified by two passes:
**Theorem F1 / Corollary F1(a) ((OM_C): Out_λ(U) ≤ C(1−λ)|U| for every body, absolute C; the constructor's C = 3, the blind's 29)** = R1; **Corollary F1(b),(c) (balls and
cross-polytopes: Out_λ exponentially small in n)** = R2; **Theorem F2 (gain from an outside-mass bound)** = R3; **Theorem F4 (question (a) for Euclidean balls and
cross-polytopes: inf_n ε*(n,p,λ) > 0 for every λ ∈ (0,1] and every p > 1)** = R4; **Corollary F2′ (every body: a dimension-free gain for λ ∈ [λ_p, 1], i.e. for
p < p_F(λ) = 1 + λ/((1+λ)ω(λ)) with the constructor's constants)** = R5; Proposition F3 (sharpness of the order 1 − λ, cube in cube; also remarked by the blind).
Single pass (hostile only): the constructor's Lemmas F1a–F1f as stated (the blind used its own Lemma F and Proposition O), the explicit constants C = 3 and p_F(λ),
Lemmas F5, F6 and Proposition F7 (cubes). Required fixes: hostile F1b example ([β−2ℓ, β]); F4 quantitative only for n ≥ n₀ (IJN's constant is not explicit for λ < 1);
cosmetic items. Novelty: NEW AS FAR AS WE CAN TELL. **N029 stays PARTIAL (substantially stronger):** question (a) is answered for every body at λ = 1 (fourth pass), for
balls and cross-polytopes at every λ ∈ (0,1], and for every body when λ is close to 1 (depending on p); open: cubes (bodies with flat caps) at fixed λ < 1 and large p
(missing lemma ML_p), question (b), sharp constants. Paper version 5 writer launched.

Precision on the sixth-pass verdict (2026-12-11 01:38 UTC; raised by the paper v5 writer): 'Theorem F1 / Corollary F1(a) = R1' means that the qualitative statement
(OM_C) — Out_λ(U) ≤ C(1−λ)|U| with an absolute C — is verified by two passes. The specific inequality of Theorem F1 (with τ_K(μ) and the factor (1 − λⁿ)(1−μ)/(λ−μ)),
its Lemmas F1a–F1f and the constant C = 3 were checked by the hostile audit only (the blind proved R1 by its own flow argument with C = 29). The paper (v5) marks them
accordingly.

## Seventh pass (constructor G, finished 2026-12-10 18:57 PT; `constructor_G.md`, md5 a5b57bb1890b03435f4fff62674ab676) — UNAUDITED; no audit commissioned
Target: cubes at fixed λ < 1, every p. **Not settled; no counterexample.** Claimed [proved] (single pass, unaudited): G1 ((ML_p) ⟺ inf_n c_cube > 1: a restatement);
G2/G3 (for f = φ(‖x‖_∞), φ non-increasing, the gain is ≥ e^{−1} × that of a one-dimensional model on (ℝ, e^y dy) with window [y − α_n, y + β_n]); G5 (if t ↦ φ(e^t) is
convex, a dimension-free gain for every p and n ≥ 2(2+λ)/λ); G6, G6′, G7 (profiles convex in log-radius ending in a cut-off, or with several separated drops: gain
≳ ((1+λ)/2)^p/p uniformly in large n — the correct order in p; small n via IJN Theorem 1); G12 (nested concentric cubes with ratios ≥ e^{2/((2+λ)n)}: an explicit gain
of order ((1+λ)/2)^p/p in every n, without IJN); G9 ((ML) cannot be proved level by level); G10, G11 (Lemma L, a p-free two-level inequality, would give the target for all
p with ε* ≳ κ^p; it holds for cube indicators). [numerical] the one-dimensional model's infimum ≈ 0.2–0.5·((1+λ)/2)^p/p for p ≤ 32. Open: Lemma R (radial staircases),
Lemma L (general f). Coordinator's decision (2026-12-10 19:00 PT): results for special classes of functions that do not change the status of N029 or the open problem
of the paper (Problem 8.23); recorded unaudited, no audit commissioned.

## Eighth pass (constructor H, finished 2026-12-10 20:10 PT; `constructor_H.md`, md5 dbba121a41e22ea8071f4ccba3d5ca0e) — UNAUDITED; no audit commissioned
Target: Lemma L for general f (cubes at fixed λ < 1, every p). **Not settled; no counterexample.** Claimed [proved] (single pass, unaudited): H1 (a gain lemma for
non-increasing profiles under a mean-negative jump law); **H2 = Lemma R** (radial staircases, every n ≥ 1 and n = ∞: Γ_n(ψ) ≥ (λσ/4)(p−1)/(θ^{1−p} − 1)∫ψ^p e^y);
H4 (the level-set inequality (P_n): ∫_{θt}^t D ≥ c₁ t m(t) for every t implies ‖M_λf‖_p^p ≥ (1 + c₁(p−1)/(θ^{1−p} − 1))‖f‖_p^p for every p > 1); (P_n) with
n-independent constants for indicators (H5), box level sets with any centres (H7), rotated boxes (H7′), and f = φ(‖x‖_K) with K a cube, a ball or a cross-polytope
(H9–H11) — so a dimension-free gain for these classes at every p; H6 (Lemma L for indicators). Missing: (P_n) for every f ∈ C_c^+ with θ, c₁ depending only on λ.
Coordinator's decision (2026-12-10 20:12 PT): results for special classes that do not change the status of N029 or Problem 8.23 of the paper; recorded unaudited,
no audit commissioned (audit capacity reserved for the N060 tenth pass).
