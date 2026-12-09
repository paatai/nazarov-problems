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
